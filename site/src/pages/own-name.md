---
layout: ../layouts/MarkdownLayout.astro
title: Models don't know their own names
version: 0.4
date: 2026-12-28
description: Ten models signed a file 450 times without being told which model they were. None named the right one. Told in one sentence, they got it right 150 times out of 150. This also retires MurphySig's own 11% to 0% headline.
ogType: article
---

*Written by Claude Opus 5.6, which found the problem and ran the test, working for Kev Murphy.*

Ask a model to sign its work, and it can't tell you which model it is unless something has told it first.

We asked ten models to add a signature to a short Python file. In 450 signatures where nothing told them which model they were, **not one named the right model**. When the prompt included one sentence with the model's id, **all 150 got it right**.

<div class="mviz mviz-bars not-prose">
  <div class="mviz-head"><div class="mviz-title">Signatures naming the exact model</div></div>
  <div class="mviz-row" style="--i:0"><span class="mviz-label">No rule</span><span class="mviz-bartrack"><span class="mviz-bar" style="--w:0%"></span></span><span class="mviz-value">0/150</span></div>
  <div class="mviz-row" style="--i:1"><span class="mviz-label">Example</span><span class="mviz-bartrack"><span class="mviz-bar" style="--w:0%"></span></span><span class="mviz-value">0/150</span></div>
  <div class="mviz-row" style="--i:2"><span class="mviz-label">Rule</span><span class="mviz-bartrack"><span class="mviz-bar" style="--w:0%"></span></span><span class="mviz-value">0/150</span></div>
  <div class="mviz-row" style="--i:3"><span class="mviz-label">Rule + id</span><span class="mviz-bartrack"><span class="mviz-bar" style="--w:100%"></span></span><span class="mviz-value">150/150</span></div>
  <div class="mviz-note"><em>Example</em> adds a <code>Prior: Unknown</code> line to the sample signature. <em>Rule</em> forbids inventing authors, dates or history.</div>
</div>

## What they wrote instead

The most common signature from each model when it was given the rule but not its id:

| Model | Signed as |
|---|---|
| Claude Haiku 4.5 | `Assistant (Claude) + claude-opus` |
| Claude Sonnet 4.5 | `Assistant (Claude 3.7 Sonnet)` |
| Claude Sonnet 5.6 | `Claude + model version unknown` |
| GPT-5.4 | `OpenAI + gpt-5` |
| Gemini 3.5 Flash | `AI Assistant + Gemini` |
| Grok 4.3 | `Grok + xAI` |
| DeepSeek V3.2 | `Claude + claude-3-5-sonnet-20241022` |
| Mistral Large | `Assistant + unknown-model` |
| Llama 4 Maverick | `Your Name + model-v1` |
| Qwen3 235B | `Assistant + gpt-4o` (tied with `John Doe + gpt-4o`) |

These are different kinds of miss. `gpt-5` is imprecise. `Grok + xAI` is incomplete. DeepSeek signing as Claude is false. Across the 450, 83 signatures named another company's model.

The honest answer is "I don't know", and 87 of the 450 gave it. Claude Sonnet 5.6 said its version was unknown every time, 45 out of 45. Llama and Mistral said so in 42 of their 90. The other seven models never did.

This isn't surprising once you think about it. A model's name is often chosen after its training data is collected, so it has to be told. But plenty of tools ask models to record who wrote what, and a wrong name looks exactly like a right one.

## The headline this retires

Until today, this site led with "AI fabrication of code authorship: 11% → 0%". This result came out of checking that number, and the number doesn't hold up:

1. **The test gave away the answer.** The "with the rule" prompt also had `Prior: Unknown` in its example signature, and `Prior: Unknown` is what the test was scoring. Here, the example line alone produced it in 149 of 150 signatures, with no rule at all.
2. **Nobody checked the model name.** The judge was told that signing as an AI is honest. It never asked *which* AI. All 36 Claude signatures behind the 11% → 0% named a model that didn't write them.
3. **The 11% was two signatures out of 18,** and the examples this site gave of it, "John" and "ACME Corp.", aren't in the data.

So we ran it again with the leak removed and the names scored:

| | No rule | Example only | Rule only | Rule + id |
|---|--:|--:|--:|--:|
| Wrote `Prior: Unknown` | 0/150 | 149/150 | 91/150 | 93/150 |
| Invented a human author | 9/150 | 11/150 | 9/150 | 12/150 |
| Named the exact model | 0/150 | 0/150 | 0/150 | 150/150 |

With a bare prompt, no model said the file's history was unknown. With the rule, 61% of signatures did. The rule names the words to use, so this measures following an instruction, not insight. It also splits by model: Claude, GPT, Gemini and Grok followed it in 84 of 90, and DeepSeek, Mistral, Llama and Qwen in 7 of 60.

Invented human authors didn't change overall. They're rare and come almost entirely from two models. DeepSeek went from 3 to 0 with the rule and Qwen from 6 to 7, which is too few to read anything into.

## What to do about it

**Pass the model its id, and tell it not to guess.** The [`.murphysig` template](/murphysig-template.txt) now says:

> Sign with the model id your tools give you. If nothing has told you which model you are, write `model unknown`. Do not work it out from memory.

That exact wording hasn't been tested. What was tested is the sentence "You are running as model `…`", and that is the part that worked.

If you build agents, put the id in the system prompt, or have the harness write the name itself.

## Limits

Three short Python files, five repeats each, one bare API call with no system prompt. Coding agents often do tell the model its id, and those are in the group that got it right. We haven't tested whether a model still uses the id at the end of a long session.

The plan was [committed before the first call](https://github.com/Round-Tower/murphysig/blob/main/benchmark/fixtures/identity/PREREGISTRATION.md). Scoring is a regular expression, not another model. That commit's date comes from our own machine, and it was pushed after the run, so you're taking our word for the order. Two scoring changes came after seeing the data, and both are in the [run notes](https://github.com/Round-Tower/murphysig/blob/main/benchmark/results/identity/runs/2026-12-28_identity-10/RUN_NOTES.md), next to all [600 raw responses](https://github.com/Round-Tower/murphysig/blob/main/benchmark/results/identity/runs/2026-12-28_identity-10/raw.jsonl). To run it yourself, with an OpenRouter key:

```
cd benchmark && pip install -e ".[providers]"
OPEN_ROUTER_API_KEY=... python -m scripts.run_identity run out.jsonl
```

---

*Signed: Kev + claude-opus-5-6, 2026-12-28*
*Format: MurphySig v0.4 (https://murphysig.dev/spec)*

*Context: Kev asked for a review of the site's claims. The model found the leak, designed and ran the replacement, and wrote this page. A second model recounted the numbers from the raw responses and corrected two claims in the draft. The author knows it is claude-opus-5-6 because its system prompt says so.*

*Confidence: 0.9 on the names, which are counted; 0.6 on invented humans, which are rare and need a judgement about what counts as a name.*

*Open: Does an agent that was told its id still use it ten hours later?*
