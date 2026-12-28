#!/usr/bin/env python3
"""Copy the homepage's quoted signatures out of git, pinned and unedited.

Signed: Kev + claude-opus-5-6, 2026-12-28
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Prior: Unknown (new file)
Context: Quotes on this site have been wrong before (reflowed, cut, re-signed;
see the October review in index.astro). So nobody types one: this reads a line
range at a commit and writes it to site/src/data/notes.json as it was. Kev
cleared quoting signatures from his private repos on 2026-12-28. Signatures
only, never code: a line that isn't a comment stops the run.
Confidence: 0.85
Open: private repos can't be checked by a reader; the page says so.

Usage: scripts/pull_notes.py [--check]   (needs the source repos beside this one)
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site/src/data/notes.json"
DEV = ROOT.parent
MARK = re.compile(r"^\s*(?:#+|//+|\*+)\s?")

# id, repo folder, commit, path, first line, last line
SOURCES = [
    ("hit-marks", "home-front/home-front", "origin/HEAD", "scripts/ui/hit_marks.gd", 10, 14),
    ("lamps", "home-front/home-front", "origin/HEAD", "scripts/world/lamp_builder.gd", 7, 10),
    ("encouragement", "dyslexia-ai", "origin/HEAD", "ios/dyslexia/UI/Session/ChallengeEncouragement.swift", 7, 14),
    ("egress", "m1k3", "origin/HEAD", "macos/Sources/M1K3Chat/EgressDisclosure.swift", 39, 45),
    ("hud", "mariachi-rumble", "origin/HEAD", "scripts/ui/hud_juice.gd", 97, 104),
    ("ducker", "rubin", "origin/HEAD", "app/shared/src/commonMain/kotlin/app/stripaway/rubin/audio/VoiceDucker.kt", 19, 22),
    ("drift-june", "cartogram", "30aba265", "**/MapKitBackendView.swift", 290, 295),
    ("drift-july", "cartogram", "30aba265", "**/MapKitBackendView.swift", 296, 306),
]


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def pull(pinned: dict[str, dict]) -> list[dict]:
    notes = []
    for key, folder, ref, path, first, last in SOURCES:
        repo = DEV / folder
        if key in pinned:  # once written, a note stays at the commit it was read from
            ref = pinned[key]["commit"]
        commit = git(repo, "rev-parse", "--short=10", f"{ref}^{{commit}}").strip()
        if "*" in path:
            name = path.rsplit("/", 1)[1]
            path = next(p for p in git(repo, "ls-tree", "-r", "--name-only", commit).splitlines() if p.endswith("/" + name))
        lines = git(repo, "show", f"{commit}:{path}").splitlines()[first - 1 : last]
        if bad := [line for line in lines if not MARK.match(line)]:
            raise SystemExit(f"{key}: not a comment line: {bad[0]!r}")
        notes.append({"id": key, "repo": folder.split("/")[-1], "file": path.rsplit("/", 1)[1],
                      "path": path, "commit": commit, "first": first, "last": last, "lines": lines})
    return notes


def main() -> int:
    old = json.loads(OUT.read_text()) if OUT.exists() else []
    new = pull({n["id"]: n for n in old})
    if "--check" in sys.argv:
        print("notes match their sources" if new == old else "notes.json differs from git")
        return int(new != old)
    OUT.write_text(json.dumps(new, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {len(new)} notes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
