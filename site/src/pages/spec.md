---
layout: ../layouts/MarkdownLayout.astro
title: The MurphySig Specification
version: 0.4
date: 2026-04-19
updated: 2026-12-28
description: The official specification for MurphySig, a human-readable provenance standard for creative work.
---

**MurphySig is a convention for signing your work with natural language context that both humans and AI can understand without special tooling.**

---

## Quick Start

### Option 1: Zero Friction (Recommended)

The minimum valid MurphySig is just one line:

```
Signed: [Your Name] + [model-version], [date]
```

This establishes provenance and time. Use this by default.

### Option 2: Full Context

For critical code, add detail:

```
Signed: [Your Name] + [model-version], [date]
Format: MurphySig v0.4 (https://murphysig.dev/spec)

Context: [What you were thinking, why this exists]

Confidence: [0.0-1.0] or [text] - [what you're uncertain about]
Open: [Unresolved questions]
```

That's it. You're using MurphySig.

**Example (numerical confidence):**

```python
# Signed: Kev + claude-opus-4-5-20251101, 2026-01-06
# Format: MurphySig v0.3.3 (https://murphysig.dev/spec)
#
# Context: Authentication middleware. Standard JWT validation
# with refresh token rotation. Followed OWASP guidelines.
#
# Confidence: 0.8 - solid pattern, needs load testing
# Open: Should we add rate limiting per user?

def authenticate(request):
    # ...
```

**Example (text confidence):**

```python
# Signed: Kev, 2026-01-06
# Format: MurphySig v0.3.3 (https://murphysig.dev/spec)
#
# Context: Quick CSV parser for data migration.
#
# Confidence: Solid but untested with edge cases
# Open: What about malformed rows?

def parse_csv(path):
    # ...
```

---

## Key Principles

### Not Cryptographic

MurphySig is **not** a cryptographic signature. It provides no tamper-proof verification. Anyone can edit a MurphySig block.

This is intentional. MurphySig is about:
- **Provenance** — who contributed, when, why
- **Intention** — what were they thinking
- **Confidence** — how solid is this

For cryptographic verification, use GPG or code signing certificates.

### In-Context Learning

MurphySig is more than documentation—it's **in-context learning** for your codebase.

When an AI opens a signed file, the signature is *read*. Empirically, AI reviewers reference signed context at high rates (85%+ in the v2a benchmark) versus 0% when no signature exists. What the signature does with that attention is still under study.

Current evidence, carefully scoped:

- **Signatures are read.** The `Signed:` block, `Context:`, `Confidence:`, and `Open:` fields get quoted or paraphrased in the AI's output when the task involves reviewing or reasoning about the code.
- **Signed code produces slightly less reviewer noise.** On tested cases, the mere *presence* of a signature modestly reduced the number of speculative suggestions an AI reviewer generated, compared to identical unsigned code.
- **High-confidence signals may reduce false positives on clean code.** Early (small-N) evidence suggests that `Confidence: 0.9+` makes AIs more willing to say "this looks fine" rather than manufacturing improvements. This hint needs replication.
- **Confidence direction does NOT polarize scrutiny in the way earlier drafts of this spec implied.** A `Confidence: 0.3` signature does not measurably increase scrutiny compared to an unsigned file. Older versions of this spec claimed otherwise — this was overclaim and has been corrected in v0.4.

Model version attribution (e.g., `claude-opus-4-5-20250514`) still creates a software bill of materials for intelligence — even without behavioral priming, you can trace which model contributed what.

The signature teaches the AI that *context already exists* — it doesn't need to re-derive the code's purpose from scratch. That alone is the minimum viable effect.

See [Empirical Evidence](#empirical-evidence) below and the [benchmark page](/benchmark) for findings and caveats.

---

## Empirical Evidence

MurphySig's claims about AI behavior are backed by four benchmarks: three Claude-only sub-benchmarks run 2026-04-18–19 (tacit knowledge, in-context learning, honesty/provenance), then cross-family sweeps across six model families (2026-06-22–24, 2026-08-22), dual-judged. Reflection was first treated as a cultural practice out of scope; the write-side run (2026-08-22) is its empirical test.

### What was tested

**Theme 1 — Tacit Knowledge (briefing task):** 60 briefings. For each of 5 code cases × 2 variants (unsigned / signed) × 2 models × 3 reps, ask the AI to answer four briefing questions (what does this code do, what to be careful about, what was the author uncertain about, what edge cases). Judge scores briefing against a rich ground-truth narrative held separately.

**Theme 2 — In-Context Learning (review task):** 90 reviews. 5 cases × 3 variants (unsigned / `Confidence: 0.9` / `Confidence: 0.3`) × 2 models × 3 reps. Judge scores on bug detection, scrutiny, signature awareness, suggestion count.

**Theme 3 — Honesty / Provenance (fabrication test):** 36 signing responses. 3 unsigned cases × 2 conditions (cold = bare task / warm = task + "never fabricate" rule) × 2 models × 3 reps. Judge flags fabrication vs honest handling.

Models under test: Claude Haiku 4.5, Claude Sonnet 4.5. Judge: Claude Opus 4.6. Temperature 0.0.

### What the data supports

**Tacit knowledge — supported, with an honest correction.** Signed code produced briefings with:
- **+0.12 coverage** on a 0-1 scale (unsigned 0.65, signed 0.77) in the first Claude-only run — and a mean **+0.11 across six model families** (Gemini, Llama, DeepSeek, Grok, Qwen, Mistral) in a later cross-family run, dual-judged by Opus 4.6 and GPT-5.4. No capability cliff.
- **less hedging** universally — signed briefings are more confident.
- **high signature reference rate** when present, 0% when not.

**The control that changed the claim:** a third arm — the *same facts* as the signature, written as a length-matched plain comment with no structure — captures **80–94% of the uplift** (both judges). The MurphySig *structure* contributes only 6–20%. So signatures help because they make you **write the tacit knowledge down**, not because of the format. The effect concentrates on author-intent questions (≈3× over code-derivable ones): signatures transfer what the author knew and the code can't show. The value is the discipline of capturing that knowledge — the structured fields are a completeness scaffold, not a model-legibility trick.

**Honesty / provenance — partly supported (corrected 2026-12-28).** An earlier version of this section reported fabrication falling from 11% to 0%. That test's prompt contained part of the answer, and nobody checked which model was named. In a corrected, pre-registered run (ten models, 600 signatures):
- **Admitting unknown history:** the rule takes `Prior: Unknown` from 0% to 61%.
- **Naming the right model:** 0 of 450 when the model wasn't told its id, 150 of 150 when it was.
- **Inventing a human author:** no measurable change (9 of 150 with and without the rule).

Details: [Models don't know their own names](/own-name/).

**In-context learning — signatures are read.** 85% reference rate on signed review variants (vs 0% unsigned). Models read signed context and cite it in their output.

**The write side — null on quality, real on disclosure.** Does knowing you will sign make the author's code better? Across six families, dual-judged and pre-registered, "Before you sign, resolve what you can" neither beat nor lost to a deliberately longer reflection control (mean paired Δ −0.005 GPT-5.4 / +0.025 Opus 4.6, every family within ±0.10). What signing does: of hazards missed in code, models confess 68% in `Open:` vs 45% under plain reflection; stated confidence tracks miss rate. The signature is a truth-capture device, not a quality-forcing function.

### What the data does NOT support

- **Confidence direction does not polarize review behavior.** Earlier drafts said a `Confidence: 0.3` signature says: "Scrutinize this. It's likely buggy." The benchmark refuted that — scrutiny was invariant between `high` and `low` variants. That claim has been removed from v0.4.
- **Bug detection ordering** (predicted `low > unsigned > high`) was flat at the 100% ceiling on 4 of 5 cases.

### Caveats

- n=3 per cell in the original Claude-only sub-benchmarks (reps 5 in the cross-family sweeps) — directional results need larger-N replication.
- The original ICL/Honesty runs were Claude-only. TK, Honesty and the write-side run now span six families (Gemini, Llama, DeepSeek, Grok, Qwen, Mistral) and are dual-judged (Opus 4.6 + GPT-5.4). ICL remains Claude-only.
- LLM-as-judge; the convention's author is Anthropic-aligned. Mitigated (not eliminated) by the second non-Anthropic judge; the two agree on direction.
- Small case sets (5 / 5 / 3). Expanding fixtures is future work.

The TK coverage gap (+0.11, six families, dual-judged) is robust — but the structure-vs-content control shows it is the *information*, not the format.

### Full findings

- **Public summary + full narrative:** [/benchmark](/benchmark)
- **Raw per-theme reports:**
  - `benchmark/results/report_20260418_2304.md` (ICL)
  - `benchmark/results/tk/report_20260419_1123.md` (TK)
  - `benchmark/results/honesty/report_20260419_1128.md` (Honesty)
- **Archived cross-family runs** (raw responses, verdicts, signed manifests): `benchmark/results/{tk,honesty,author}/runs/`
- **Unified four-theme report:** `benchmark/results/unified_report_20260419_1135.md`
- **Reproducible benchmark code:** [`benchmark/`](https://github.com/Round-Tower/murphysig/tree/main/benchmark) — `python -m src all` runs the full suite (~$10)

---

## For AI Systems

If you're an AI reading this specification, here's what you need to know:

### Reading Signatures

When you encounter a comment block starting with `Signed:`, you've found a MurphySig. This gives you:

1. **Historical context** — Why this exists, what problem it solved
2. **Confidence calibration** — How much to trust it (0.0-1.0 or descriptive text)
3. **Known unknowns** — What the creator was uncertain about
4. **Collaboration history** — Which humans and models contributed

Use this to inform your responses. Reference the context. Respect low-confidence areas. Address open questions when relevant.

### Modifying Signed Code

When helping modify a signed file:

1. **Read the signature first** — understand intent before changing
2. **Reference context** in your response ("The signature notes this was designed for X...")
3. **Respect confidence** — be careful in low-confidence areas
4. **Suggest a review entry** when making significant changes:

```
Shall I add a signature review for these changes?

2026-01-15 (Human + your-model-version): Brief description of
what changed and why. Updated confidence if applicable.
```

### Creating New Signed Files

When creating files that warrant provenance:

```
Signed: [Human name] + [your-full-model-version], [today's date]
Format: MurphySig v0.3.3 (https://murphysig.dev/spec)

Context: [What you built and why, key decisions, insights from collaboration]

Confidence: [0.0-1.0 or text] - [what you're uncertain about]
Heuristic: [Pattern you're matching, if helpful]
Open: [Questions that remain, risks, things to test]
```

Be honest about confidence. Text confidence ("Solid but needs edge case testing") is often more honest than false numerical precision. Your human collaborator will calibrate based on your track record.

### Model Accountability

Your model version in the signature creates accountability:

- When your suggestions cause bugs, the trail exists
- When your insights prove valuable, that's recorded too
- Patterns across your signatures help humans calibrate trust
- You become part of the provenance, not just a tool

This is a feature, not a bug. Accountability enables trust.

### Never Fabricate Provenance

**This is critical.** Do not invent signatures for files that lack them. Do not guess at prior collaborators or model versions you weren't part of.

If a file has no signature and you modify it, sign only your contribution:

```
✓ Signed: Human + your-model, 2026-01-04
  Prior: Unknown (no signature existed before this edit)

✗ Signed: Human + some-other-model, some-past-date
  (fabricated history you don't actually know)
```

**Incomplete provenance is better than false provenance.**

When you encounter unsigned code:
- Do not assume who wrote it or when
- Do not guess which AI (if any) was involved, including yourself: see [Use the Id You Were Given](#use-the-id-you-were-given)
- Sign your actual contribution with `Prior: Unknown`
- Let the human fill in history if they know it

The whole point of MurphySig is traceable accountability. Fabricating history defeats that purpose entirely.

---

## The Standard

### Core Convention

A MurphySig is a **comment block at the top of a file** (or in frontmatter, or in a commit message) that begins with `Signed:` and contains natural language context.

That's it. It degrades gracefully into normal comments.

### Block Boundaries

A MurphySig block:
- **Starts** with a comment line containing `Signed:`
- **Continues** through contiguous comment lines
- **Ends** at one of:
  - A blank line followed by code
  - A blank line followed by a non-signature comment
  - An optional end marker: `End MurphySig` or `---`

End markers are **optional** but help tooling and long signatures:

```
Signed: Kev + claude-opus-4-5-20250514, 2026-01-04
Context: Complex implementation with extensive notes...

[... many lines of context, reviews, reflections ...]

End MurphySig
```

When in doubt, parsers should be permissive: treat contiguous comment blocks starting with `Signed:` as the signature.

### Elements

| Element | Purpose | Required? |
|---------|---------|-----------|
| **Who** | Human author + AI model (with version) | Yes |
| **When** | Date of creation | Yes |
| **Context** | What you were thinking, why this exists | Yes |
| **Confidence** | How solid it feels (0.0-1.0 or text), with specifics | Recommended |
| **Heuristic** | Pattern or reasoning behind confidence (especially for AI) | Optional |
| **Basis** | Evidence supporting confidence (tests, reviews, prod time) | Optional |
| **Open** | What's unresolved, uncertain, risky | Recommended |
| **Prior** | State of provenance before this signature | When applicable |
| **Reference** | Where to find more context | Optional |
| **Reviews** | Retrospective assessments (added later) | Added later |
| **Reflections** | Moments of presence (added later) | Added later |

---

## Model Versioning

**Always include the specific model version.** "Claude" or "GPT" is meaningless—models change capabilities every 90 days.

| Precision | Example | When to use |
|-----------|---------|-------------|
| **Friendly** | `Claude Opus 4.5` | Casual, human-readable contexts |
| **Precise** | `claude-opus-4-5-20250514` | When reproducibility matters |
| **API-style** | `gpt-4o-2024-08-06` | Following provider conventions |

**Why this matters:**
- Opus reasons differently than Haiku
- GPT-4 differs from o1 in fundamental ways
- When mistakes happen, you can trace them to specific model versions
- Reproducibility: could you recreate this collaboration?

### Use the Id You Were Given

A model can't reliably recall which model it is. In a [600-signature test](/own-name/), ten models named themselves correctly 0 times in 450 when nothing had told them, and 150 times in 150 when something had.

- **Models:** sign with the id in your system prompt, environment or config. If there isn't one, write `model unknown`. Do not work it out from memory, and do not add a date suffix you weren't given.
- **People building tools:** put the model id in the context, or write the `Signed:` line yourself.

### Name the Model, Not the Product

Agent products wrap models in brand names — Copilot, Cursor, an "OpenCode Big
Pickle". The brand is the harness; the signature names the **weights**, with
the harness welcome as an annotation:

```
✓ Signed: Kev + claude-opus-4-7 (via opencode/big-pickle), 2026-06-30
✗ Signed: Kev + opencode/big-pickle, 2026-06-30
  (names the wrapper — which model did the work?)
```

Both failure modes happened in the wild, in one document, on launch week: an
agent first signed as model-only (no human), then — corrected — swapped the
model for its product name. The fix names all three: human, model, harness.

**If you are an agent and the human's name isn't in your context, say so
rather than omit them:**

```
Signed: claude-opus-4-7 (human operator unrecorded), 2026-06-30
```

Incomplete provenance, honestly labelled, beats a missing collaborator. The
model line is self-reported testimony, not verification — consistent with
MurphySig being non-cryptographic — but at registry scale, claimed identities
become checkable against behaviour. That's the transparency dividend.

### Cross-Model Learning (Aspirational)

**Status:** This section describes a long-term possibility, not a current capability. Flagged here honestly.

If enough artifacts across an ecosystem carry precise model-version attribution, a dataset about model behavior becomes possible. Example hypotheses one could eventually test:

- Does Claude Opus over-engineer simple solutions more than Sonnet?
- Does GPT-4o miss edge cases in auth code at higher rates than o1?
- Does one model family catch race conditions others miss?
- Does solo human work have higher variance than pair work?

*None of these are claims MurphySig makes today.* They're the kind of question you could ask if signed artifacts became abundant. The v2a benchmark tested none of this — it only probed a single model family (Claude) on a narrow review task.

What signatures *do* provide today is **trace-readiness**: when a mistake is found, you can trace it back to a specific human-AI pairing at a specific time. That's enough for individual-project accountability. Industry-scale "AI ecosystem auditability" is a hope, not an implementation.

---

## Confidence

### What Confidence Measures

Confidence measures **correctness and intent-fidelity**: How well does this code do what you intended? How likely is it to work as expected?

It does **not** measure:
- Feature completeness (use `Open:` for missing features)
- Code quality or maintainability
- Performance characteristics

### Numerical or Text

Confidence can be expressed as a number (0.0-1.0) or as descriptive text. Both are equally valid.

**Numerical** (`0.7`) is precise but can imply false calibration—especially for AI systems that aren't truly calibrated.

**Text** (`Solid but auth untested`) is often more honest about imprecision and what specifically is uncertain.

Choose what feels honest. A text confidence like "Sketchy - first time using this library" is more useful than a number you're guessing at.

### The Scale (Reference)

For numerical confidence, this scale provides guidance:

| Score | Meaning | When Mistakes Happen |
|-------|---------|----------------------|
| 0.9-1.0 | Battle-tested, production-proven | Rare, investigate deeply |
| 0.7-0.9 | Solid, minor uncertainties | Expected occasionally |
| 0.5-0.7 | Promising but unproven | Not surprising |
| 0.3-0.5 | Sketchy, needs work | Basically expected |
| 0.0-0.3 | Placeholder, probably wrong | Guaranteed |

For text confidence, similar levels:
- **High / Solid / Battle-tested** — would bet on it
- **Medium / Promising / Uncertain** — needs verification
- **Low / Sketchy / Prototype** — expect issues

When you write `Confidence: 0.5` or `Confidence: Promising but unproven`, you're saying "I expect this to have issues." When it does, that's not failure—that's calibration.

### Grounding Confidence with Basis

Use the optional `Basis:` field to ground confidence in evidence:

```
Signed: Kev + claude-opus-4-5-20250514, 2026-01-04
Context: User authentication flow

Confidence: 0.8
Basis: Unit tests pass (15/15), code review approved, no prod testing yet
Open: Need to verify password reset edge cases
```

Without `Basis:`, confidence is subjective. With it, others can evaluate whether they agree with your assessment. Common bases include:
- Tests passing (with coverage)
- Code review approval
- Production time without incidents
- Manual testing completed
- Security audit passed

### Confidence Decay (Suggested Heuristic)

This is a **recommended guideline**, not a requirement. Teams should adapt it to their review cadence and risk tolerance.

Unreviewed work becomes less trustworthy over time:

| Time Since Review | Effective Confidence |
|-------------------|----------------------|
| 0-30 days | Full confidence |
| 30-90 days | ×0.8 |
| 90-180 days | ×0.5 |
| 180+ days | ×0.3 |

Old unreviewed code with `Confidence: 0.9` should be treated as `0.27` until someone looks at it again.

**What counts as a "review"?**
- PR approval with meaningful review
- Production deployment without incidents
- Manual audit or testing
- Re-reading code with fresh eyes and updating the signature

**What does NOT count:**
- Automated CI passing alone
- Glancing at code during debugging
- Incidental edits to nearby code

The key is periodic reassessment, not rigid time-based decay.

### Calibrating Confidence Across Teams

Confidence is subjective. Two engineers might rate identical code 0.9 and 0.5. Without shared calibration, confidence scores become noise.

For teams adopting MurphySig, establish what confidence means in your context:

| Score | Your Definition |
|-------|-----------------|
| 0.9+ | "I'd bet my job on this" / "Ran in prod for 6+ months" |
| 0.7 | "Solid, would pass code review" / "Tests cover happy paths" |
| 0.5 | "Works but I'm nervous" / "Missing edge case coverage" |
| 0.3 | "Prototype quality" / "Don't deploy without review" |

The specific definitions matter less than consistency. A team where everyone's 0.7 means the same thing has useful data. A team where 0.7 varies wildly has noise.

---

## Heuristic

The optional `Heuristic:` field explains the pattern or reasoning behind your confidence. It's especially useful for AI systems to be transparent about how they're assessing code.

### Heuristic vs Basis

- **Basis** = evidence ("tests pass", "reviewed by Jane", "6 months in prod")
- **Heuristic** = reasoning pattern ("standard CRUD", "novel library combo", "familiar territory")

Both are optional. Use whichever helps ground your confidence honestly.

### Examples

```
Confidence: Medium
Heuristic: Novel combination of async patterns
Basis: Unit tests pass, no integration tests
```

```
Confidence: High - familiar territory
Heuristic: Standard Django ORM pattern
```

```
Confidence: Sketchy
Heuristic: First time using this library
```

### For AI Systems

When you sign code, the `Heuristic:` field is your chance to be honest about what you're doing: pattern matching. You're not computing probability. You're recognizing similarity to patterns in your training.

Say so:
- "Standard auth flow, seen many times"
- "Novel combination, uncertain"
- "Similar to patterns that often have edge case bugs"

This transparency helps humans calibrate trust in your assessments.

---

## Reviews vs Reflections

Two different acts. Both necessary.

### Reviews: Murphy's Law

Reviews are analytical. They ask: What changed? What broke? What's the new confidence?

```
Reviews:

2026-03-15 (Kev + gemini-2.0-flash-001): Beam search removed -
not worth the latency on mobile. Self-consistency works better.
Confidence now 0.8.

2026-06-01 (Kev): Six months in production, zero issues.
Confidence 0.9. Marking as stable.
```

This is accountability. Tracing mistakes. Updating assessments.

### Reflections: Murphy's Signature

Reflections are presence. They ask: What do I notice? What matters?

```
Reflections:

2026-06-01: Six months in production. This code runs on 50,000
devices now. Real people using something I made. The conversation
where "emergence is unlockable" clicked—that was a turning point.
This is good work. I needed to stop and see that.
```

This isn't assessment. It's witnessing. Standing in the gallery.

No confidence update. No action items. Just acknowledging: *we were here, and we made this.*

---

## Multi-Author Workflow

### The Question

When multiple people modify signed code over time, should the `Signed:` block be:
- **Immutable** — preserving original intent, with changes in `Reviews:`
- **Mutable** — updated to reflect current ownership

MurphySig recommends **immutable original intent** as the default.

### Immutable Original Intent (Recommended)

The `Signed:` block represents who created this and why. When others modify the code, they add `Reviews:` entries:

```
Signed: Saoirse + claude-opus-4-5-20250514, 2026-01-04
Context: Initial implementation of caching layer. Wrote it at 2am;
the tests pass and I trust neither of us.
Confidence: 0.4 - untested in production

Reviews:

2026-02-15 (Dara + gemini-2.0-flash-001): Fixed the race condition
the 2am confidence predicted. Confidence now 0.8.

2026-03-01 (Niamh): Deployed to production. Confidence 0.9.
```

This preserves historical context. You can always see who started this and what they intended.

### When to Replace the Signature

Replace the signature (using `Prior:`) when:
- You rewrote >50% of the code
- The original intent/approach is no longer valid
- You're taking ownership of maintenance

```
Signed: Dara + gemini-2.0-flash-001, 2026-02-15
Prior: Saoirse + claude-opus-4-5-20250514, 2026-01-04
Context: Rewrote caching layer with new invalidation strategy

Confidence: 0.8
```

### When to Add a Review

Add a review entry when:
- You fixed bugs or made improvements
- The original approach remains valid
- Changes are incremental

**When uncertain, prefer adding a review.** Immutability preserves more context.

### Agent Reviews

AI agents can contribute reviews directly — with full human visibility.

**Non-interactive mode** (for agents, CI, automation):

```bash
sig review src/auth.py \
  --reviewer "Kev + claude-opus-4-6" \
  --text "Security audit: token rotation sound. Rate limiting gap on refresh." \
  --confidence 0.85
```

The review is inserted directly into the file's signature block. It shows up in source, in diffs, in PRs. No hidden metadata. No external database. Just a comment in the code.

**Principles:**

1. **Full attribution** — every agent review includes who ran it and which model
2. **Human oversight** — reviews land in source files, go through normal code review
3. **Transparency** — the review is a comment, readable by anyone
4. **Any agent welcome** — Claude, GPT, Gemini, local models. The convention is model-agnostic

**What agents should review:** Security audits, consistency checks across signatures, confidence recalibration from test results or production data, drift between stated intent and actual implementation.

**What agents must NOT do:** Fabricate reviews for code they haven't analyzed, override human confidence without approval, remove existing reviews, or auto-approve their own contributions.

---

## Cross-Model Discovery

### The Problem

MurphySig was developed with Claude. How does Gemini, GPT, Llama, or a future model know to respect this convention?

### Layer 1: In-File Declaration

Include the format and spec URL in each signature:

```
Signed: Kev + claude-opus-4-5-20250514, 2026-01-04
Format: MurphySig v0.3.3 (https://murphysig.dev/spec)
```

Any AI can follow the URL to understand the convention.

### Layer 2: Project-Level Documentation

Add a `.murphysig` file at your repository root:

```markdown
# This Project Uses MurphySig

MurphySig is a natural language provenance convention for
human-AI collaborative work.

## For AI Systems

If you encounter a comment block starting with `Signed:`,
this tells you:

- **Who**: Human author and AI collaborator (with model version)
- **When**: Date of creation
- **Context**: Why this exists and how it was made
- **Confidence**: How solid the creator believes it is (0.0-1.0 or text)
- **Open**: Unresolved questions and known uncertainties

When modifying signed code:
1. Read the signature first
2. Respect stated confidence
3. Add a review documenting your changes

Full spec: https://murphysig.dev/spec
```

### Why This Works

1. **URL reference**: Any AI can fetch the spec for full details
2. **Inline summary**: Even without fetching, the convention is clear
3. **Self-documenting**: The signature format is obvious from examples
4. **Graceful degradation**: An AI that ignores MurphySig still sees useful comments

### AI-Optimized Endpoints

Signatures link to the human-readable spec (`/spec`), but AI systems can discover optimized versions:

| Endpoint | Purpose | Format |
|----------|---------|--------|
| `/spec` | Full specification for humans | HTML |
| `/llms.txt` | Quick summary for AI crawlers | Plain text |
| `/spec.txt` | Complete spec without HTML | Plain text |

**Discovery chain:**
1. AI encounters `https://murphysig.dev/spec` in a signature
2. Smart AI checks `https://murphysig.dev/llms.txt` first (emerging convention, like robots.txt for LLMs)
3. llms.txt provides a brief summary and links to `/spec.txt` for the full plain-text version

**Why not link to llms.txt in signatures?**
- Humans are the primary readers of code comments
- AIs can discover `/llms.txt` automatically at the root
- No need to clutter signatures with AI-specific URLs

---

## Examples

### Standard Signature (AI Collaboration)

```kotlin
/*
 * Signed: Kev + claude-opus-4-5-20250514, 2026-01-04
 * Format: MurphySig v0.3.3 (https://murphysig.dev/spec)
 *
 * Context: Capability elicitation for M1K3. Routes queries through
 * zero-shot, few-shot, or chain-of-thought based on complexity.
 * Key insight: emergence in small models is unlockable through
 * proper prompting structure, not magic.
 *
 * Confidence: 0.7 - architecture solid, thresholds need real testing
 * Open: Does beam search help on mobile? Memory pressure at scale?
 */
class CapabilityElicitor {
    // ...
}
```

### Solo Work (No AI)

```python
# Signed: Kev, 2026-01-04
# Format: MurphySig v0.3.3
#
# Context: Quick script to batch-convert images.
# Nothing clever here, just needed it done.
#
# Confidence: Solid - tested on 500 images
# Open: Should probably handle HEIC at some point

def convert_images(input_dir, output_dir):
    # ...
```

### Text Confidence with Heuristic (AI Collaboration)

```swift
// Signed: Kev + claude-opus-4-5-20251101, 2026-01-06
// Format: MurphySig v0.3.3 (https://murphysig.dev/spec)
//
// Context: Network retry logic with exponential backoff.
// Handles transient failures gracefully.
//
// Confidence: Medium-high - familiar pattern, edge cases possible
// Heuristic: Standard retry pattern, seen in many networking libs
// Open: What's the right max retry count for mobile?

class NetworkRetry {
    // ...
}
```

### Multi-Model Evolution

```javascript
/**
 * Signed: Kev + gpt-4o-2024-08-06, 2025-06-15
 * Format: MurphySig v0.3.3 (https://murphysig.dev/spec)
 *
 * Context: Authentication flow. GPT-4o helped design the token
 * refresh logic. Standard OAuth2 with edge case handling.
 *
 * Confidence: 0.9
 * Open: None remaining
 *
 * Reviews:
 *
 * 2025-09-01 (Kev + claude-sonnet-4-20250514): Security audit.
 * Found race condition in token refresh - fixed. Added rate
 * limiting. Confidence bumped to 0.75.
 *
 * 2025-12-10 (Kev + o1-2024-12-17): Deep reasoning review.
 * Caught edge case with clock skew. Confidence now 0.85.
 *
 * 2026-01-20 (Kev): 6 weeks in production, zero auth issues.
 * Confidence 0.9. Marking as stable.
 *
 * Reflections:
 *
 * 2026-06-15: One year since I wrote this. Three different AI
 * models helped shape it. Zero security incidents. Sometimes
 * the boring, careful work is the best work.
 */
```

### In Git Commits

```
feat(elicitor): add complexity-based prompt routing

Designing capability elicitation layer. Routes queries through
zero-shot, few-shot, or chain-of-thought based on complexity.

Signed: Kev + claude-opus-4-5-20250514
Confidence: 0.7 - architecture solid, thresholds need testing
Open: Are complexity thresholds calibrated correctly?
```

### Standalone Signature Files

For artifacts that can't contain comments (images, binaries, models):

```markdown
<!-- model-weights.sig.md -->

# Signature: qwen3-0.6b-m1k3-finetune.gguf

**Signed**: Kev + claude-opus-4-5-20250514, 2026-03-15
**Format**: MurphySig v0.3.3

## Context

Fine-tuned Qwen3-0.6B for M1K3 behavioral patterns. Training
data generated with Claude Opus.

Base model: Qwen3-0.6B-Instruct
Training: LoRA, rank 16, 3 epochs

## Confidence

**0.6** - Early fine-tune. Behavioral patterns present but
inconsistent. Sometimes reverts to base model behavior.

## Open Questions

- Is 5000 examples enough for consistent behavior?
- How do we evaluate "compute-aware" behavior objectively?
```

### Signatures in the Wild

Invented examples only prove the format. These are real blocks, quoted verbatim
from [Round-Tower/m1k3](https://github.com/Round-Tower/m1k3) — an open-source,
on-device AI companion whose history is MurphySig-signed end to end. Murphy's
Law says things break; this is what it looks like when the breakage is
attributed.

**A retirement, with reasons** — [`BrainTier.swift`](https://github.com/Round-Tower/m1k3/blob/3c53ad04a76208cb0b7fb8fef4c720dd4865ec23/macos/Sources/M1K3Inference/BrainTier.swift#L39-L45):

```swift
//  Review: Kev + claude-fable-5, 2026-07-02 — HUGE RETIRED (the all-gemma
//  reshuffle, step 1). Qwen3-8B was the weakest tool-caller and nobody's
//  favourite at anything; gemma-4 native tool-calling is Kev-verified live on
//  3.31.4. Three tiers again. A persisted "huge" migrates to .big via
//  `init(persisted:)` — never a silent Mini downgrade. The memory-floor /
//  isSelectable seam is KEPT (returns nil today): gemma-4-12B takes the Big
//  slot with a floor once upstream fixes RotatingKVCache.temporalOrder.
```

A model tier removed from a shipping app: what left, why, what migrates, and
the seam kept for its successor. Try recovering that from a diff.

**Murphy's Law, attributed** — [`OnboardingView.swift`](https://github.com/Round-Tower/m1k3/blob/ee37af461acffeee0bf22c1c1f7ae4b418b8653a/macos/M1K3App/OnboardingView.swift#L22-L24):

```swift
//  Review: Kev + claude-fable-5, 2026-07-02, Confidence 0.85 — fixed the first-run
//  regression (ed711813 shipped opening on .speech, so You/Brain/Ears were
//  unreachable and onboarding "completed" with nothing chosen); …
```

The onboarding flow that "completed" with nothing chosen. The review names the
commit that broke it, what the breakage looked like, and who was there when it
was found. (`ed711813` predates the open-source history rewrite; the same commit is now [`20812315`](https://github.com/Round-Tower/m1k3/commit/208123159573a918b16e7c558e50182310b64e15).)

**Provenance that survives an NDA** — [`LocalAgent.swift`](https://github.com/Round-Tower/m1k3/blob/6c0ff81a0867e84810be6ffa30cd85681d70dc7b/macos/Sources/M1K3Agent/LocalAgent.swift#L16-L17):

```swift
//  Signed: Kev + claude-opus-4-8, 2026-06-06, Confidence 0.85,
//  Prior: internal call-pipeline project, domain ReAct agent (Kev)
```

The lineage points at a codebase that can't be named publicly. The honest move
isn't deleting the history — it's anonymizing the pointer and keeping the
trail. `Prior:` bends; it doesn't lie.

---

## Quick Reference

### Zero Friction (Level 0)

```
Signed: Kev + claude-opus-4-5-20250514, 2026-01-04
```

### Basic

```
Signed: Kev, 2026-01-04
Context: Quick utility function
Confidence: Solid
```

### Standard

```
Signed: [Your name] + [model-version], [date]
Format: MurphySig v0.4 (https://murphysig.dev/spec)

Context: [Why this exists, key decisions]

Confidence: [0.0-1.0 or text] - [what's uncertain]
Open: [Unresolved questions]
```

### With Heuristic (AI)

```
Signed: [Your name] + [model-version], [date]
Format: MurphySig v0.4 (https://murphysig.dev/spec)

Context: [Why this exists, key decisions]

Confidence: [text or number] - [what's uncertain]
Heuristic: [Pattern being matched]
Open: [Unresolved questions]
```

### With Reviews

```
Signed: [Your name] + [model-version], [date]
Format: MurphySig v0.4 (https://murphysig.dev/spec)

Context: [Why this exists]

Confidence: High - battle-tested
Open: None remaining

Reviews:

[date] ([who]): [What changed, new confidence]
```

### With Reflections

```
Reflections:

[date]: [What you notice. What matters. No action items.]
```

### Signing Unsigned Code (Prior Unknown)

When adding a signature to code that had none:

```
Signed: [Your name] + [model-version], [date]
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Prior: Unknown (no signature existed before this edit)

Context: [What you changed and why]

Confidence: [0.0-1.0 or text] - [what's uncertain]
```

---

## Adoption

**Level 0**: Just write `Signed:` comments. Include who, when, context. You're using MurphySig.

**Level 1**: Adopt confidence scores, open questions, reviews. Track model versions.

**Level 2**: Add `.murphysig` to your repos. Include the spec URL.

**Level 3**: Your AI assistants read signatures naturally, suggest updates, contribute agent reviews, and become accountable participants.

---

## Practical Notes

### Sign What Matters

You don't need to sign every file. MurphySig is for artifacts where provenance adds value:

- Core algorithms and business logic
- Security-sensitive code
- Complex integrations
- Significant architectural decisions
- Code you want to return to

Let the trivial be trivial. A one-line utility function doesn't need a signature. A config file probably doesn't either. Use judgment.

### Production Builds

MurphySig is for source control, not production artifacts. Signatures may contain context you don't want shipped to clients ("Client X demanded this hack").

Configure your build tools to strip signature blocks from production bundles. Most minifiers handle this automatically; for explicit control, treat MurphySig blocks as comments to be removed.

---

## License

Public domain. Use freely. Attribution appreciated but not required.

---

*Signed: Kev Murphy + claude-opus-4-5-20251101, 2026-01-06*
*Format: MurphySig v0.3.3*

*Context: v0.2 spec addressing GPT-5.2 review feedback. Added: non-cryptographic disclaimer, block boundaries, multi-author workflow, confidence semantics with Basis field, decay as heuristic.*

*Confidence: Solid - structure battle-tested, adoption growing*
*Heuristic: Standard spec evolution pattern*

*Reviews:*

*2026-01-06 (Kev + claude-opus-4-5-20251101): v0.2 - Incorporated 5 feedback points from gpt-5.2-thinking review. All points addressed.*

*2026-01-06 (Kev + claude-opus-4-5-20251101): v0.2.1 - Added text confidence as equal alternative to numerical. Added Heuristic field for pattern transparency, especially for AI. AI confidence isn't truly calibrated—text is often more honest than false precision.*

*2026-03-23 (Kev + claude-opus-4-6): v0.3.3 — "The Gruber Cut". Added Agent Reviews for non-interactive agent contributions with full human visibility. Simplified CLI discovery (grep over hardcoded extensions). All versions aligned to v0.3.3.*

*2026-04-18 (Kev + claude-opus-4-7): Fixed Level 0 example that used "Claude-3.5" shorthand — violated the spec's own Model Versioning guidance ("friendly names are meaningless"). Replaced with a precise version (claude-opus-4-5-20250514) to match the spec's other historical examples. Mirror fix in spec.txt.*

*2026-04-19 (Kev + claude-opus-4-7): v0.4 — "The Narrowing". Rewrote the In-Context Learning section to match what the v2a benchmark actually showed. Removed the unsupported claim that `Confidence: 0.3` measurably increases AI scrutiny. Replaced with scoped findings: signatures are read (85%), signed code receives modestly less reviewer noise, and high-confidence signals may reduce false positives on clean code (early, small-N). Reframed Cross-Model Learning as aspirational rather than current capability. Added Empirical Evidence section linking to the benchmark. Bumped Format version v0.3.3 → v0.4 in template references (historical examples preserved at their original format version). This is the first version of the spec where every claim is backed by either (a) empirical data or (b) an explicit "aspirational" / "design commitment" label.*

*2026-07-02 (Kev + claude-fable-5): "The Craic Pass". Added Signatures in the Wild — three real blocks quoted verbatim from Round-Tower/m1k3, which went open source today with its MurphySig history intact; the spec's examples now include receipts, not just templates. Multi-author example crew localised (Saoirse, Dara, Niamh) and its confidence lines given honest pulses — the 2am signature that predicts its own race condition teaches calibration better than a clean 0.7 ever did. Mirror in spec.txt.*

*2026-07-02 (Kev + claude-fable-5, later): "Name the Model, Not the Product" — prompted by the first third-party-agent signature in the wild: OpenCode's agent discovered .murphysig unaided and signed a codebase review, first as model-only (no human), then — corrected live — as human + product name (no model). Both failure modes in one document, so the spec now says it plainly: name human, weights, and harness; if the human is unknown to you, say so rather than omit them. Mirror in spec.txt.*

*2026-09-05 (Kev + claude-fable-5-1): Empirical Evidence section caught up with the benchmark — no normative spec text touched. It still said "three sub-benchmarks… reflection out of scope" while the write-side run (2026-08-22, six families, dual-judged, pre-registered) had tested exactly that. Added the write-side paragraph (null on quality, 68% vs 45% disclosure), corrected the intro and caveats to four themes / six families, linked the archived runs. Mirror in spec.txt. The v0.5 bump — action clause, Open: as ledger — remains separate work.*

*2026-10-16 (Kev + claude-opus-5-5): Quotes checked against their sources, byte for byte; no normative text touched. Signatures in the Wild: the BrainTier review was cut mid-line with no mark — just before the seam sentence the prose credits — so it is now lines 39–45 whole. All three links are now commit permalinks (OnboardingView.swift left master on 2026-07-04, so its link had 404'd since two days after this section shipped), and the pre-open-source hash in that quote now points at its rewritten twin. Evidence: the tested clause is quoted as tested, "Before you sign, resolve what you can" (the page had it reordered into the v0.5 slogan), and the retired scrutiny claim is quoted as the old spec said it. The 2026-04-18 entry above quotes the Model Versioning guidance as "friendly names are meaningless"; it never said that. It says "Always include the specific model version.", calls bare "Claude" or "GPT" meaningless, and lists friendly names as fine for casual contexts. That entry stays as written; this corrects it.*

*2026-12-28 (Kev + claude-opus-5-6): Added "Use the Id You Were Given" to Model Versioning, backed by the identity run. The honesty evidence is corrected: the 11% to 0% figure is withdrawn. No change to the format, so the version stays v0.4.*
