<p align="center">
  <a href="https://murphysig.dev">
    <img src="assets/hero.svg" alt="MurphySig — sign your work. A real MurphySig types itself out, quoted verbatim from the module docstring of this repo's benchmark/src/heuristic_scorer.py: Signed, Format, Context and Confidence 0.6, then its Reviews: a 2026-07-12 entry that reports the validation the signature asked for (a coin flip) and lowers the confidence to 0.4, and a 2026-10-06 lint pass with no behaviour change. A confidence meter fills to 0.6 and drops to 0.4." width="100%">
  </a>
</p>

<h1 align="center">MurphySig</h1>

<p align="center">
  <strong>A natural-language provenance convention for human-AI collaborative code.</strong><br>
  No tooling required. Empirically tested. Honest about uncertainty.
</p>

<p align="center">
  <a href="https://murphysig.dev/signed/Round-Tower/murphysig/"><img alt="MurphySig" src="https://murphysig.dev/badge/Round-Tower/murphysig.svg"></a>
  <a href="https://murphysig.dev"><img alt="Site" src="https://img.shields.io/badge/site-murphysig.dev-1a1a1a?style=flat-square"></a>
  <a href="https://murphysig.dev/spec/"><img alt="Spec" src="https://img.shields.io/badge/spec-v0.4-2563eb?style=flat-square"></a>
  <a href="https://murphysig.dev/benchmark/"><img alt="Benchmark" src="https://img.shields.io/badge/benchmark-empirical-16a34a?style=flat-square"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-Unlicense-737373?style=flat-square"></a>
</p>

---

## What it is

A MurphySig is a comment block in the file it describes, in the language you already write in. A real one — Cartogram's 9.0.5 hotfix, `MapStylesAdapter.kt` lines 117–128 at commit 295a6ba5, verbatim:

```
     * Signed: Kev + claude-opus-4-6, 2026-03-02
     * Format: MurphySig v0.1 (https://murphysig.dev/spec)
     *
     * Context: Hotfix 9.0.5 — deferred MapView.onDestroy() to next frame via view.post{}
     * to narrow the race window between Maps SDK lite mode's posted Runnables and bitmap
     * recycling. The crash is entirely inside Google's obfuscated code (lib6.lite.ac.run)
     * with zero app code in the stack trace. This mitigation narrows the window but cannot
     * close it — the proper fix is replacing lite MapViews with snapshot ImageViews.
     *
     * Confidence: 0.6 - narrows the race but doesn't eliminate it; budget devices with
     * slower SoCs may still hit the window. No way to unit test a Maps SDK internal race.
     * Open: Should we pursue the snapshot-to-ImageView refactor for the style picker?
```

That's the whole thing. AIs read it. Humans read it. Nothing breaks if you ignore it.

## Why bother

1. **You can see what the model didn't check.** The diff shows what changed. The signature says how sure the author was and what is still open, in the file, where the next person or model will read it. In a year of my own repos, one signed file in five says that something was left unchecked. ([What the models wrote down](https://murphysig.dev/practice/))

2. **It helps the next reader.** Models brief unfamiliar code better when it's signed: +0.11 coverage across six families. A plain comment with the same facts does 80–94% as well, so the value is in writing it down, not in this format. ([Benchmark](https://murphysig.dev/benchmark/))

It won't make the code better. We tested that and found no effect.

## Quick start — pick one

**Sign one file (zero install):** copy the comment block above, paste at top of any file, fill it in.

**Provision a whole repo (one command):**
```bash
curl -sL https://murphysig.dev/init | bash
```
Writes a `.murphysig` declaration at root. Prepends `@.murphysig` to your `CLAUDE.md` if you have one. Idempotent.

**Use the CLI (optional convenience):**
```bash
git clone https://github.com/Round-Tower/murphysig.git
ln -s "$PWD/murphysig/bin/sig" /usr/local/bin/sig

sig init                # write .murphysig in current repo
sig add <file>          # interactive sign of a file
sig review <file>       # add a Reviews: entry on a previously-signed file
sig gallery             # list all signed files
sig questions           # list all open Open: questions
```

## Confidence scale

| Score   | Meaning                          |
|---------|----------------------------------|
| 0.9+    | Battle-tested, production-proven |
| 0.7–0.9 | Solid, would pass code review    |
| 0.5–0.7 | Works but unproven               |
| 0.3–0.5 | Prototype quality                |
| 0.0–0.3 | Placeholder, probably wrong      |

Text values are also valid (`Confidence: High`, `Confidence: untested`). The number is for honesty, not precision.

## The honest rule

The rule, verbatim from the [`.murphysig` template](https://murphysig.dev/murphysig-template.txt):

> Do not invent signatures for files that lack them. If a file has no
> signature and you modify it, sign only your contribution with
> `Prior: Unknown`. Do not invent authors, dates, or collaborator
> model versions you weren't part of.

With the rule in context, models admit a file's history is unknown in 61% of signatures, against none without it. It doesn't help a model name itself: ten models got their own name right 0 times in 450 when nobody told them, and 150 times in 150 when somebody did. So the template also says to use the id you were given, or write `model unknown`. ([Models don't know their own names](https://murphysig.dev/own-name/))

## Empirical evidence

Claude-only runs in April 2026, cross-family sweeps in June and August (six families, two judges), and a pre-registered identity run in December (ten models, scored without a judge). Fixtures, runners and archived raw runs in [`benchmark/`](./benchmark/).

| Finding                                                | Result                              |
|--------------------------------------------------------|-------------------------------------|
| **Identity** — does a model name itself correctly?     | **0 of 450** when not told its id, **150 of 150** when told (ten models) |
| **Honesty** — does the rule get unknown history admitted? | `Prior: Unknown` 0% → 61% |
| **Honesty** — does the rule stop invented human authors? | No measurable effect (9 of 150 either way) |
| **Tacit knowledge** — signed code briefs better        | **+0.11 coverage across six families** (+0.12 in the first, Claude-only run) |
| **Tacit knowledge** — is it the format or the information? | **The information.** A length-matched plain comment captures 80–94% of the gain |
| **Confidence direction** — does 0.3 vs 0.9 polarize AI review? | No measurable effect (deleted from spec in v0.4) |
| **Write side** — does knowing you'll sign make the code better? | **Null** vs a matched reflection control (−0.005 / +0.025, two judges); misses move into `Open:` (68% vs 45%) |

An earlier version of this table claimed the rule took fabrication from 11% to 0%. That test's prompt contained part of the answer, so the claim is withdrawn. Full methodology and per-case data are on the [benchmark page](https://murphysig.dev/benchmark/).

## Read more

- **[Full Specification](https://murphysig.dev/spec/)** — the canonical document
- **[Benchmark](https://murphysig.dev/benchmark/)** — what's true, what's not, why
- **[Models don't know their own names](https://murphysig.dev/own-name/)** — the December result
- **[What the models wrote down](https://murphysig.dev/practice/)** — a year of practice, counted from git
- **[Registry](https://murphysig.dev/signed/)** — public repos signed with MurphySig, refreshed nightly
- **[Launch field report](https://murphysig.dev/launch/)** — 90 days of using it on my own code
- **[Plain text spec](https://murphysig.dev/spec.txt)** · **[llms.txt](https://murphysig.dev/llms.txt)** — for AI systems

## License

[The Unlicense](LICENSE). Public domain. Use freely. Attribution appreciated but not required.

## Contributing

Reading the spec critically and pushing back is the most valuable contribution. Independent re-runs of the [identity test](./benchmark/fixtures/identity/PREREGISTRATION.md) are the next most useful: it costs a few dollars and is scored by a regular expression. Open an issue, open a PR, or just `.murphysig` your public repo — the nightly sweep will put you on the [registry](https://murphysig.dev/signed/) with a badge for your README.

—

<p align="center">
  Built by <a href="https://round-tower.ie">Kev Murphy</a>. Signed.
</p>

<!--
Signed: Kev + claude-fable-5-1, 2026-09-05
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Prior: Unknown (the file carried no signature of its own; the Signed: block
above is a worked example, not provenance)

Context: The 2026-09-05 evidence table (six-family honesty row, format-vs-
information row, write-side null) is my contribution; the rest of the README
is Kev's across a year of rewrites (see git log). Signed because the gallery
was reading the example as the file's signature, which is the exact confusion
the spec warns about.

Confidence: 0.8 - the numbers are copied from the archived runs; the prose
around them is older and not mine to vouch for.
Open: Should the README carry a review entry per benchmark theme as they land?

Reviews:

2026-10-07 (Kev + claude-opus-5-5): The top banner is now assets/hero.svg,
generated by scripts/hero/build_hero.py (animated, self-contained; the old
og-image.png hotlink retired), still linking murphysig.dev. Its chips quote
this README, the benchmark one qualified "(Claude)" as the table is. No prose
below the banner changed. Confidence 0.85.

2026-10-16 (claude-opus-5.5): On Kev's call, the banner quotes a real
signature, verbatim (benchmark/src/heuristic_scorer.py lines 6–25 at 39b539f),
in place of a sample on a made-up file. The alt text now describes that
signature, Format line included. No prose below the banner changed.
Confidence 0.85, held.

2026-10-16, later (Kev + claude-opus-5-5): "What it is" showed Cartogram's 9.0.5
hotfix signature re-signed with this README's own session (claude-opus-4-7,
2026-04-23) and Format v0.4; the file says claude-opus-4-6, 2026-03-02, v0.1,
and three sentences had been cut unmarked. It is now the real block,
MapStylesAdapter.kt lines 117-128 at cartogram 295a6ba5, verbatim, which
retires the Prior line's "worked example, not provenance". The honest rule
is now the template's paragraph verbatim (it carried a bold lead the template
never had and dropped the first sentence). Confidence 0.85.

2026-12-28 (Kev + claude-opus-5-6): The 11% to 0% claim is withdrawn here and in
the banner's chip; the evidence table carries the identity run. "Why bother"
leads with what a signature discloses, which /practice now measures. The
signature quoted under "What it is" is unchanged. Confidence 0.85.
-->
