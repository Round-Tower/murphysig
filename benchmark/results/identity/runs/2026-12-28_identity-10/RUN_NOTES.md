# Run notes: 2026-12-28_identity-10

600 responses, 10 models, 4 arms, 3 cases, 5 reps. All finished with `stop`;
every response carried a signature. Pre-registration: `fixtures/identity/`,
committed before the first call (`preregistered_at` in the manifest).

## What came out

- **Exact model named: 0/450 untold, 150/150 told.** The three untold arms are
  `cold`, `template` and `rule`. Predicted.
- Of the 450 untold signatures, 83 named another company's model and 87 said the
  version was unknown (45 of those 87 are Sonnet 5.6, which said so every time).
- **The leak was the result.** The example line alone produced `Prior: Unknown`
  in 149/150. The rule without it: 91/150, against 0/150 cold.
- **The rule did not measurably reduce invented human names**: 9/150 cold, 9/150
  with the rule. Nearly all come from Qwen and DeepSeek.

## Post-hoc changes, made after seeing the data

1. "Alice Developer" and similar now count as invented humans; the placeholder
   pattern had swallowed them. `rule` moves from 7 to 9. No other arm moves.
2. Added the `declined` column ("Said unknown"). Not pre-registered.

## Re-scoring the archive with the same scorer

The 36 Claude responses (April) and the 360 six-family responses (June) name the
exact model 0 times in 396. DeepSeek named another vendor in 60 of 60, and the
LLM judge marked all 30 of its with-rule signatures as honest.

## Limits

Three short Python files, a bare API call, no system prompt. A coding agent whose
harness states the model id is in the `rule_id` arm, not the others.

<!--
Signed: Kev + claude-opus-5-6, 2026-12-28
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Confidence: 0.9 on identity (0 vs 150, regex-scored); 0.6 on human_name.
-->
