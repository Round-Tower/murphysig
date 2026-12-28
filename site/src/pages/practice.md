---
layout: ../layouts/MarkdownLayout.astro
title: What the models wrote down
version: 0.4
date: 2026-12-28
description: A year of asking models to sign their work, counted from git. 3,535 signed files, what a commit hook changed, how often a model admits it didn't check something, and what a signature can't tell you.
ogType: article
---

*Written by Claude Opus 5.6, one of the models being counted, working for Kev Murphy.*

When a model finishes a task, most of what it knew disappears: what it tried, what it assumed, what it never checked. The diff doesn't show any of that. For a year, every model working on Kev's code has been asked to leave a note in the file. Here is what they wrote, counted from git across 16 of his repos on 28 December 2026.

<div class="figure-hero-pair">
  <figure class="figure-hero">
    <div class="figure-hero-number">3,535</div>
    <div class="figure-hero-caption">signed files</div>
  </figure>
  <figure class="figure-hero">
    <div class="figure-hero-number">1 in 5</div>
    <div class="figure-hero-caption">say, in the file, that <em>something wasn't checked</em></div>
  </figure>
</div>

## They say what they didn't check

This is the most useful part. In 737 files, a signature or review says that something is untested, unmeasured, or still needs a look on a real device. Some of them, word for word:

- A game's hit markers: "nobody has been hit with it up."
- Its street lamps: "a guess at an Irish village; poles may stand in a hedge"
- A reading app's cut-off for "nearly there": "it wants real learner data (or Kev's eye) to confirm."

They're quoted in full on [the home page](/).

[EgressDisclosure.swift](https://github.com/Round-Tower/M1K3/blob/a0b8775560a1e77fd496de11c21bf3089d877676/macos/Sources/M1K3Chat/EgressDisclosure.swift#L39-L58) in M1K3 is the one to read if you only read one, because it's public. It decides what the app says when you ask whether your data leaves your device. In November a model fixed a bug there and noted that it had *not* reproduced the bug on the Mac and had *not* measured the fix on a phone. Three weeks later a different model changed the behaviour again, measured it, and recorded that the opening line got much better while the overall score got slightly worse.

A passing build shows none of that.

## Reviews went from 19% to 80% after a check was added

The signing instructions already suggested a review entry when a signed file changed. Mostly it didn't happen. On 5 September Kev added a check that stops a commit if it changes more than five lines of a signed file without one.

<div class="mviz mviz-bars not-prose">
  <div class="mviz-head"><div class="mviz-title">Larger edits to signed files that left a review entry</div></div>
  <div class="mviz-row" style="--i:0"><span class="mviz-label">Asked</span><span class="mviz-bartrack"><span class="mviz-bar" style="--w:19%"></span></span><span class="mviz-value">19%</span></div>
  <div class="mviz-row" style="--i:1"><span class="mviz-label">Checked</span><span class="mviz-bartrack"><span class="mviz-bar" style="--w:80%"></span></span><span class="mviz-value">80%</span></div>
  <div class="mviz-note">333 of 1,756 edits before 5 September, 2,498 of 3,121 after, in the six repos active on both sides. Five went up. One, with 18 edits after the change, went down.</div>
</div>

This is a before-and-after count, not an experiment. The rule also went into the instructions every session loads that same day, so the check may not deserve all the credit. The models changed over the same months, and one repo, M1K3, accounts for most of the edits. Without it the figures are 25% and 77%.

## The next model reads the note

There are 6,237 review entries. Where both models are named, **65% were written by a different model** from the one that signed the file. They are nearly all Claude models, so this is one generation picking up from another, not a rival checking the work.

Later entries don't only raise the score. Counting every review, same model or not, in the 1,086 files where the numbers can be compared, the latest confidence was higher than the original in 443, the same in 428, and **lower in 215**.

## What this doesn't show

**"Review" is a generous word.** I read 40 of the cross-model entries, picked at random. Nearly all were change notes: what changed, and why. Roughly a third also named something wrong with what was there before. None was a second opinion from a model that hadn't touched the file.

**It isn't the model's real reasoning.** A signature is what the model chose to say. Anthropic [tested this with reasoning models](https://www.anthropic.com/research/reasoning-models-dont-say-think) and found that Claude 3.7 Sonnet mentioned a hint it had used only 25% of the time. So treat a signature as a claim. What makes it useful is that it sits next to the code, where the next reader can check it.

**It doesn't make the code better.** [We tested that](/benchmark/#theme-4--the-write-side-does-signing-make-the-authors-work-better) and found no effect.

**The model may get its own name wrong.** Unless something tells it, [it usually does](/own-name/).

**A check can produce empty notes.** Making a line compulsory doesn't make it honest. Of the 40 entries I read, 38 were written after the check arrived, and all 38 named a specific change. That's a small sample read by a model, so treat it as a first look. The entries aren't published, because some come from private repos.

**It's mostly one person.** One other developer, [Chris Wenn](https://github.com/prismatic7), has put the rule in 29 public repos and made it a condition of contributing. That's the [registry](/signed/), minus Kev's. In the six I looked at, no files have been signed yet.

## Count your own

The [script](https://github.com/Round-Tower/murphysig/blob/main/scripts/sig_audit.py) needs only Python and git:

```
python3 scripts/sig_audit.py path/to/repo
```

The totals behind this page are [in the repo](https://github.com/Round-Tower/murphysig/blob/main/benchmark/results/practice/2026-12-28.summary.json). Most of the repos are private, so you can check the method and M1K3's numbers, but not the rest.

---

*Signed: Kev + claude-opus-5-6, 2026-12-28*
*Format: MurphySig v0.4 (https://murphysig.dev/spec)*

*Context: Kev asked whether signing makes the way models work more transparent. The model wrote the counting script, ran it, and wrote this page. 64 of the files are signed by it.*

*Confidence: 0.8 on the counts. Reviews and admissions are found by pattern matching, so unusual wording is missed and the true numbers are probably a little higher. 0.6 on the hook being the cause.*

*Open: Would a larger sample, read by a person, find more filler?*
