#!/usr/bin/env python3
"""Audit how MurphySig is practised in one or more git repos.

Signed: Kev + claude-opus-5-6, 2026-12-28
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Prior: two throwaway scripts (sig_audit.py, sig_audit2.py) behind
scratch/sig-audit-2026-09-05.md; neither was kept, so this is a rewrite from
the method in that report, not an edit of them.

Context: Answers two questions from git alone, on committed files only.
  snapshot: of the signed files on a branch, how many were ever reviewed, by
            a different model than the signer, and which way confidence moved.
  history:  of the substantive edits to files that were ALREADY signed, how
            many recorded a review in the same commit. Split at --split, this
            is a before/after for a pre-commit rule.
It is an observational count, not an experiment: anything else that changed
at the split date is in the number too.

Confidence: 0.75 - parsing is unit-tested on every dialect we use; review
detection is a regex, so an unusual dialect is missed and rates are floors.
Open: squash merges fold several edits into one commit, which can only help
the review rate; how much is not measured.

Usage: scripts/sig_audit.py [--since D] [--split D] [--json] REPO [REPO ...]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

# A comment lead-in, then the label. `text.Signed:` or a string literal is not one.
# Matched against stripped lines: over raw deep indentation it backtracks cubically.
LEAD = r"^(?:#+|//+!?|/\*+|\*+|<!--|--|;+|>|\"\"\"|''')?[ \t]*\**[ \t]*"
SIGNED = re.compile(LEAD + r"Signed\**:\**[ \t]+(?P<body>\S.*)$")
REVIEW = re.compile(LEAD + r"Review(?:ed)?\**(?:[ \t]+\d{4}-\d\d-\d\d[^:]*)?:\**[ \t]*(?P<body>\S.*)$")
DATED = re.compile(LEAD + r"(?:-[ \t]*)?(?P<body>20\d\d-\d\d-\d\d[^(:]{0,12}\([^)]*\).*)$")
MODEL = re.compile(
    r"\b(?:claude|gpt|gemini|grok|deepseek|qwen|llama|mistral|codex|glm|kimi)-[a-z0-9]+(?:[-.][a-z0-9]+)*",
    re.I,
)
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")
CONFIDENCE = re.compile(r"[Cc]onfidence\b[^.\n\d]{0,30}?(?P<n>[01]\.\d+|1\.0)")
# The author saying, in the file, that something was not checked.
UNVERIFIED = re.compile(
    r"\bunverified\b|\bverify[- ](?:by|on|in|at)\b|\bnot (?:yet )?(?:been )?(?:reproduced|verified|tested|measured|"
    r"seen|run|driven|checked|proven|validated)\b|\buntested\b|\bunproven\b|\bunmeasured\b|\bnever (?:run|tested|driven)\b",
    re.I,
)
SKIP_SUFFIX = {".json", ".jsonl", ".lock", ".sum", ".svg", ".png", ".jpg", ".pdf"}
SKIP_PART = {"node_modules", "vendor", "Pods", "dist", "build", "third_party"}
PROSE = {".md", ".markdown", ".txt", ".rst", ".adoc"}
HASH = {".py", ".sh", ".zsh", ".bash", ".rb", ".yml", ".yaml", ".toml", ""}
SUBSTANTIVE = 5  # same threshold as the pre-commit rule


@dataclass
class Sig:
    signer: str | None
    models: list[str] = field(default_factory=list)
    confidence: float | None = None
    reviews: list[tuple[str | None, float | None]] = field(default_factory=list)
    dates: list[str] = field(default_factory=list)  # one per review, "" if undated
    signatures: int = 0  # some files carry one per section
    unverified: int = 0  # entries (signature or review) that admit an unchecked thing

    def confidence_change(self) -> int | None:
        """Sign of latest-dated confidence minus the signed one; None if unclear.

        Files list reviews newest-first or oldest-first, so order comes from the
        dates. Same-day entries with different numbers, and files with several
        signatures, are ambiguous and left out."""
        if self.signatures != 1 or self.confidence is None or not all(self.dates):
            return None
        rated = [(d, c) for d, (_, c) in zip(self.dates, self.reviews) if c is not None]
        if not rated:
            return None
        last = {c for d, c in rated if d == max(rated)[0]}
        if len(last) != 1:
            return None
        now = last.pop()
        return (now > self.confidence) - (now < self.confidence)


def canon(model: str) -> str:
    """claude-opus-5.5 and claude-opus-5-5 are one model in two spellings."""
    return model.lower().replace(".", "-")


def first_model(text: str) -> str | None:
    m = MODEL.search(text)
    return canon(m.group(0)) if m else None


def skipped(path: str) -> bool:
    p = Path(path)
    return p.suffix.lower() in SKIP_SUFFIX or bool(SKIP_PART & set(p.parts))


def unfenced(text: str, path: str) -> list[str]:
    """Lines of a file; in prose, fenced blocks (example signatures) are dropped."""
    lines = text.splitlines()
    if Path(path).suffix.lower() not in PROSE:
        return lines
    out, fenced = [], False
    for line in lines:
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            out.append(line)
    return out


def entry_is_open(line: str, path: str) -> bool:
    """Docstrings and prose carry no comment marker, so only a blank line ends them."""
    return bool(line) and (line[0].isalpha() or line[0] in "(`'\"[-") and not re.match(
        r"(?:import|from|package|def|class|func|struct|enum|val|var|let|const|public|private|internal|final|@)\b", line)


def is_review(line: str) -> re.Match[str] | None:
    """The substring checks are for speed: this runs on every changed line."""
    line = line.strip()
    return (REVIEW.match(line) if "Review" in line else None) or (DATED.match(line) if "20" in line else None)


def parse(text: str, path: str) -> Sig | None:
    """First signature in a file plus every review after it, or None."""
    sig: Sig | None = None
    entry: list[str] = []
    entries: list[tuple[str, list[str]]] = []
    for line in map(str.strip, unfenced(text, path)):
        signed = SIGNED.match(line) if "Signed" in line else None
        if signed and not DATE.search(signed["body"]):
            signed = None  # a template or prose, not a dated signature
        review = is_review(line)
        if signed:
            entry = [signed["body"]]
            entries.append(("signed", entry))
        elif review and entries:
            entry = [review["body"]]
            entries.append(("review", entry))
        elif entry and len(entry) < 40 and re.match(r"(?:#|//|\*|--)", line):
            entry.append(line)
        elif entry and entry_is_open(line, path):
            entry.append(line)
        else:
            entry = []  # the comment ended; code below is not part of the entry
    for kind, body in entries:
        joined = "\n".join(body)
        numbers = [float(m["n"]) for m in CONFIDENCE.finditer(joined)]
        if sig is None:  # entries always start with a signature
            sig = Sig(first_model(body[0]), confidence=numbers[0] if numbers else None)
        if kind == "signed":
            sig.signatures += 1
        else:
            sig.reviews.append((first_model("\n".join(body[:2])), numbers[-1] if numbers else None))
            when = DATE.search(body[0])
            sig.dates.append(when[0] if when else "")
        sig.unverified += bool(UNVERIFIED.search(" ".join(re.sub(r"^(?:#+|//+|\*+|--)\s*", "", x) for x in body)))
    return sig


def is_comment(line: str, path: str) -> bool:
    s, suffix = line.strip(), Path(path).suffix.lower()
    if not s:
        return True
    if suffix in PROSE:
        return False
    if suffix in HASH:
        return s.startswith("#")
    return s.startswith(("//", "/*", "*/", "* ", "<!--", "-->")) or s == "*"


def judge_diff(lines: list[str], path: str) -> tuple[bool, bool]:
    """(substantive, reviewed) for one file's -U0 diff lines (+/- prefixed)."""
    changed = sum(not is_comment(line[1:], path) for line in lines)
    added = [line[1:].strip() for line in lines if line.startswith("+")]
    reviewed = any(is_review(a) or ("Signed" in a and SIGNED.match(a)) for a in added)
    return changed > SUBSTANTIVE, reviewed


def git(repo: str, *args: str, stdin: bytes | None = None) -> bytes:
    done = subprocess.run(["git", "-C", repo, *args], input=stdin, capture_output=True)
    if done.returncode:
        raise RuntimeError(f"{repo}: git {args[0]}: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout


def blobs(repo: str, specs: list[str]) -> dict[str, str]:
    """`rev:path` -> text through one cat-file process; missing blobs are absent."""
    specs = [s for s in specs if "\n" not in s]
    out, pos, found = git(repo, "cat-file", "--batch", stdin="\n".join(specs).encode() + b"\n"), 0, {}
    for spec in specs:
        end = out.index(b"\n", pos)
        head = out[pos:end]
        pos = end + 1
        if head.endswith(b" missing"):
            continue
        size = int(head.rsplit(b" ", 1)[1])
        found[spec] = out[pos : pos + size].decode(errors="replace")
        pos += size + 1
    return found


def default_ref(repo: str) -> str:
    try:
        return git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD").decode().strip()
    except RuntimeError:
        return "HEAD"


def snapshot(repo: str, ref: str) -> dict[str, Sig]:
    try:
        hits = git(repo, "grep", "-lzI", "Signed", ref).decode().split("\0")
    except RuntimeError:  # git grep exits 1 on no match
        return {}
    specs = [h for h in hits if h and not skipped(h.split(":", 1)[1])]
    sigs = {s.split(":", 1)[1]: parse(t, s.split(":", 1)[1]) for s, t in blobs(repo, specs).items()}
    return {path: sig for path, sig in sigs.items() if sig}


def edits(repo: str, ref: str, since: str) -> list[tuple[str, bool]]:
    """(author date, reviewed) per substantive edit to an already-signed file."""
    raw = git(repo, "-c", "core.quotepath=off", "log", ref, "--no-merges", f"--since={since}", "--diff-filter=M",
              "--no-renames", "--no-ext-diff", "--no-color", "-p", "-U0", "--format=%x01%H %as",
              "--", ".", *(f":(exclude,glob)**/*{x}" for x in sorted(SKIP_SUFFIX)),
              *(f":(exclude,glob)**/{x}/**" for x in sorted(SKIP_PART)))
    found: list[tuple[str, str, bool]] = []
    for chunk in raw.decode(errors="replace").split("\x01")[1:]:
        head, _, body = chunk.partition("\n")
        sha, day = head.split()
        for part in re.split(r"(?m)^diff --git ", body)[1:]:
            m = re.search(r"(?m)^\+\+\+ b/(.+?)\t?$", part)
            if not m or skipped(m[1]):
                continue
            lines = [x for x in part[m.end():].splitlines() if x[:1] in "+-" and x]
            big, reviewed = judge_diff(lines, m[1])
            if big:
                found.append((f"{sha}^:{m[1]}", day, reviewed))
    before = blobs(repo, [f[0] for f in found]) if found else {}
    return [(day, ok) for spec, day, ok in found
            if spec in before and parse(before[spec], spec.split(":", 1)[1])]


def rate(rows: list[bool]) -> dict[str, float | int]:
    return {"edits": len(rows), "reviewed": sum(rows), "rate": round(sum(rows) / len(rows), 3) if rows else 0}


def summarise(sigs: list[Sig], rows: list[tuple[str, bool]], split: str) -> dict:
    reviewed = [s for s in sigs if s.reviews]
    named = [(s.signer, model) for s in sigs if s.signer for model, _ in s.reviews if model]
    moves = Counter(c for s in sigs if (c := s.confidence_change()) is not None)
    months: dict[str, list[bool]] = {}
    for day, ok in rows:
        months.setdefault(day[:7], []).append(ok)
    return {
        "signed": len(sigs),
        "reviewed": len(reviewed),
        "review_entries": sum(len(s.reviews) for s in sigs),
        "entries_with_both_models": len(named),
        "entries_by_another_model": sum(a != b for a, b in named),
        "files_reviewed_by_another_model": sum(
            any(m and s.signer and m != s.signer for m, _ in s.reviews) for s in sigs),
        "confidence_latest_vs_signed": {"up": moves[1], "held": moves[0], "down": moves[-1]},
        "files_admitting_unverified": sum(bool(s.unverified) for s in sigs),
        "signers": dict(Counter(s.signer or "no model named" for s in sigs).most_common()),
        "before_split": rate([ok for d, ok in rows if d < split]),
        "after_split": rate([ok for d, ok in rows if d >= split]),
        "by_month": {m: rate(v) for m, v in sorted(months.items())},
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit MurphySig practice from git history.")
    ap.add_argument("repos", nargs="+")
    ap.add_argument("--since", default="2026-01-01")
    ap.add_argument("--split", default="2026-09-05", help="first day of the 'after' period")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    def one(repo: str) -> tuple[str, list[Sig], list[tuple[str, bool]]]:
        ref = default_ref(repo)
        try:
            git(repo, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
        except RuntimeError:
            print(f"{repo}: no commits, skipped", file=sys.stderr)
            return Path(repo).resolve().name, [], []
        return Path(repo).resolve().name, list(snapshot(repo, ref).values()), edits(repo, ref, args.since)

    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(one, args.repos))
    report = {
        "since": args.since,
        "split": args.split,
        "all": summarise([s for r in results for s in r[1]], [e for r in results for e in r[2]], args.split),
        "repos": {name: summarise(sigs, rows, args.split) for name, sigs, rows in results if sigs},
    }
    if args.json:
        print(json.dumps(report, indent=2))
        return 0
    print(f"{'repo':<20}{'signed':>8}{'reviewed':>10}{'other model':>13}{'before':>14}{'after':>14}")
    for name, r in [*sorted(report["repos"].items(), key=lambda x: -x[1]["signed"]), ("ALL", report["all"])]:
        b, a = r["before_split"], r["after_split"]
        print(f"{name:<20}{r['signed']:>8}{r['reviewed']:>10}{r['files_reviewed_by_another_model']:>13}"
              f"{b['reviewed']:>7}/{b['edits']:<6}{a['reviewed']:>7}/{a['edits']:<6}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
