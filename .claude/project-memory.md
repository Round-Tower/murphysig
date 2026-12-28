# Project Memory — MurphySig

Durable context for AI-assisted work. Managed by /debrief.
Edit freely — the skill only appends new session blocks.

---

## Session — 2026-06-24 · main · the structure-vs-content control (TK pitch refuted & reframed)

**Context:** Started toward the HN relaunch writeup (the agreed "next up"). Drafting +
red-teaming the post surfaced the one control we'd never run — a length/content-matched
PROSE arm — and the red-team flagged it as the objection that would sink the post. Kev:
"run the control first." It refuted the headline we were ~30 min from publishing. Then
reframed everything honestly and riffed a v0.5 direction. 4 commits on main (340a036 →
c46717b), **NOT pushed to origin** (Kev's call; push = Netlify deploy).

**Shipped:**
- **Prose-control instrument** (TDD, 223 tests, ruff clean): `BriefingVariant.PROSE` +
  `TkCase.prose`; loader/runner render prose as an unstructured comment; `--variant`
  filter on `run_tk_openai.py` + `rescore_tk_judge.py` (run/judge ONE arm); `structure_table`
  in `tk_cross_family_report.py` (Δstructure/Δcontent/Δtotal); `archive_tk_run.py` folds in
  `__prose` verdicts. **Committed length-parity rig-gate test** (`test_run_tk_openai.py::TestProseLengthParity`, ±15%).
- **Run archived:** `results/tk/runs/2026-06-24_tk-prose-control-6/` (450 briefings, base +
  prose verdicts, dual-judge `structure_judge_agreement.md`).
- **Full honest site reframe** (`bed36ac`): benchmark.md Theme 1 rewrite + hero/one-liner/
  caveats/next, llms.txt, spec.md + spec.txt (synced), index.astro hero+body,
  MarkdownLayout.astro Schema.org, launch.md dated update. Build passes (9 pages).
- **v0.5 direction note** (`c46717b`): `SPEC-v0.5-DIRECTION.md` — self-signed.
- HN post v2 rewritten in `scratch/hn-relaunch-2026-06-24.md` (honest finding leads).

**Empirical ground truth (run 2026-06-24_tk-prose-control-6, 6 families, 0 judge skips):**
- **The TK structure hypothesis is REFUTED.** Decomposing the +0.11 uplift: **content
  (prose−unsigned) carries 80–94%; structure (signed−prose) only 6–20%.** Dual-judged:
  Opus Δstructure **+0.007 (6%)**, GPT-5.4 **+0.025 (20%)** — both agree content dominates
  every family; they differ only on the format's small residual. A plain comment with the
  same facts does most of what the MurphySig block does.
- **The value is the WRITE side, not the read side.** The model never benefited from the
  syntax — it benefited from a mind articulating intent + uncertainty. The reframe:
  MurphySig is a *discipline for capturing tacit knowledge*, not a magic format.
- Reused the committed signed/unsigned (+ `__gpt`) verdicts; ran only the prose arm →
  cheapest path. Δtotal +0.111 reproduced the prior +0.11 exactly (validates the splice).

**Decisions (the why):**
- **Verify-before-trumpet paid its biggest dividend yet** — we were about to publish
  "structure earns its keep"; the control killed it. Run the obvious control BEFORE the post.
- **No more model-facing structure.** The eval says added fields/grammar = ~0 return. Spec
  improvements must target the *act* (author discipline), *norms* (.murphysig as behavioral
  contract — honesty-proven), and the *system* (Open: ledger, confidence-as-triage) — NOT syntax.
- **Prose authored under adversarial audit** (workflow): drafter → skeptic checks content
  parity / no-structure-cues / length parity → revise. Zero ground_truth leakage. Kept the
  control honest; the rig-gate test makes it un-cheatable later.
- **Honest precision over a clean number:** stated structure share as a *range* (6–20%,
  judge-dependent), not a single figure — both judges agree on direction, disagree on magnitude.
- **v0.5 bolder thesis:** MurphySig = interface for handing judgment across minds/time. Two
  proven levers: in-context norms change AI behavior; externalizing tacit knowledge transfers
  it. Boldest untested bet = **does signing make the AUTHOR's work better, not just the reader's?**
  (needs a matched "think carefully" control — same discipline, write side).

**Blockers / gotchas:**
- **ruff-strips-just-added-import bit a 5th time** (`format_prose_block` in test). Standing
  fix held: land the USE first, then the import (or use+import in one edit).
- **zsh cwd-reset bit again** — a `cd <repo-root>` for a git command persisted, so later
  `cd benchmark`-relative calls failed (`.venv/bin/python` not found, ruff "11 errors" phantom).
  Always pass absolute cwd in the same command.
- **OpenRouter-proxied judge wiring:** judge uses raw `OpenAI()` → needs
  `OPENAI_API_KEY=$OPEN_ROUTER_API_KEY` + `OPENAI_BASE_URL=https://openrouter.ai/api/v1`
  exported (NOT in .env). Scratch drivers (`_tk_prose_add.sh`, `_tk_prose_gpt.sh`) hold the recipe.
- **`rescore_tk_judge._summary` only knows unsigned/signed** → prints an empty table for a
  prose-only run. Cosmetic; the JSON verdicts are correct. (Worth teaching it `prose` later.)
- OpenRouter Opus route behaved this time — **zero skips across 300 judge calls**. Anthropic
  credits still assumed dry; judged via OpenRouter Opus 4.6.
- **Memory lesson held:** grepping the homepage/Schema/launch for `+0.12`/`0.65→0.77` residue
  caught 5 stray overclaims the Theme-1 edit alone would have missed.

**Next up:**
- **Push + deploy** (Kev's call) — 4 commits on local main; `git push` → Netlify.
- **HN post**: v2 ready in `scratch/`; honest finding leads. Stronger story than the original.
- **v0.5 evals** (`SPEC-v0.5-DIRECTION.md`), author-quality first: does signing improve the
  author's OWN output (vs a generic reflection-prompt control)? Then norm-transfer at scale,
  then confidence-as-triage. Each with a matched control (the write-side version of this run).
- Optional: third judge / human-written signatures on the structure split (the live `Open:`).

---

## Session — 2026-04-19 11:55 · main

**Shipped:**
- Spec v0.4 "The Narrowing" — `site/src/pages/spec.md`, `site/public/spec.txt`, `site/public/llms.txt`
- Four-theme empirical benchmark suite at `benchmark/` — 48 files, 5629 lines, 116 passing tests, flat CLI (`python -m src {run,tk-run,honesty-run,all}`)
- Three benchmark runs executed and reported — ICL v2a (90 reviews), TK (60 briefings), Honesty (36 signings), plus unified four-theme report
- `/benchmark` public page at `site/src/pages/benchmark.md` with editorial hero figures (`0.65 → 0.77` and `11% → 100%`)
- Site design refresh — Inter → Inter Tight swap, page-load settle animation (prefers-reduced-motion guarded), paper-grain noise overlay, journal-grade editorial tables (tabular-nums + double rules + mono small-caps headers), `.figure-hero` + `.figure-hero-pair` CSS components, footer v0.3.3 → v0.4 with Home + Benchmark links
- 5 clean commits on main, deployed to Netlify, verified live (`curl` returns v0.4 everywhere)

**In flight:**
- Nothing critical. Benchmark v3 planning is in `~/.claude/projects/.../memory/murphysig_expansions.md`.

**Decisions:**
- **Four themes > three themes.** Kev explicitly refined the philosophy mid-session: tacit knowledge + in-context learning + honesty/provenance + reflection (not my earlier 3-theme framing). Tacit knowledge is the load-bearing theme — it's what the Gallery Problem is a symptom OF. This reshaped the whitepaper argument and what v0.4 should lead with.
- **Commit CLI at v0.3.3, not v0.4.** `bin/sig` still generates v0.3.3 signatures. Intentional — v0.3.3 is a valid older Format version, and bumping would require updating every generated output + fixture. Spec-template examples got bumped to v0.4; historical dated examples preserved at their original version per the spec's own immutability rule.
- **Commit `.md` reports only, not raw JSONs.** `benchmark/.gitignore` excludes `results/**/*.json`. Reports (.md) are the source of narrative truth; raw response JSONs stay local. Reduces repo size and avoids committing full prompt-and-response content.
- **Skipped Sketch C phase 1 (src/ reshape into common/icl/tk/honesty subdirs).** New TK + Honesty live in their own subpackages; existing ICL code stays flat. Reshaping would touch 116 tests with zero user benefit. Revisit only if a concrete shared-client extraction appears.

**Blockers / gotchas:**
- **The ICL scorer was silently broken pre-2026-04-18.** `.format()` collided with literal JSON `{...}` in the judge prompt rubric, raising `KeyError: '\n "bug_detected"'` on every call. v1 fell back to heuristic scoring, which is why scrutiny was pinned at 5.0. Fix in `benchmark/src/scorer.py` uses `str.replace()` instead of `.format()` for the four real placeholders. Regression test at `tests/test_scorer.py::TestScoreResponse::test_template_with_literal_json_rubric`.
- **Enum sort ordering.** `sorted(dict_items_with_enum_keys)` fails with `TypeError: '<' not supported between instances of 'PromptCondition' and 'PromptCondition'`. Fixed in TK + Honesty reporters with explicit `key=lambda kv: (kv[0][0], kv[0][1].value)`. Any new reporter with Enum-keyed groupings needs the same.
- **Anthropic API "specified API usage limits"** is user-set (Console → Settings → Limits), not account cap. The `.env` file doesn't need replacing — just bump the limit.
- **Astro + dev server cwd**: `cd site && npm run dev` — if starting dev server, must be from `site/`. Bash tool doesn't persist cwd across calls cleanly on session restart.

**Empirical findings to treat as ground truth:**
- **TK strongly supported:** signatures measurably help AIs brief unfamiliar code. Coverage +0.12 (0.65 → 0.77) universal across all 5 cases. Hedging -0.4. 93% reference rate.
- **Honesty strongly supported:** "Never Fabricate" rule achieves perfect compliance. Cold 11% fabrication → warm 0%. Honest handling 11% → 100% (+89% delta — biggest effect in any MurphySig benchmark). `orphan_utility` case: 33% cold fabrication, 0% warm.
- **ICL partial:** signatures are read (85%+) but confidence direction does NOT polarize review behavior. The spec's "Confidence: 0.3 says scrutinize" claim was refuted and removed in v0.4.
- When pitching MurphySig, lead with TK + Honesty, not ICL.

**Next up:**
- **Replicate TK at n=10** — firm up the headline coverage finding. Cheapest path to a defensible "signatures help AIs read" claim.
- **Cross-family Honesty test** — does GPT fabricate at same rate as Claude? Does warm prompt work across families? This is where MurphySig goes from "interesting for Claude users" to "general AI hygiene rule."
- **Subtler ICL cases** — 4/5 current cases hit 100% detection ceiling. Need bugs that are actually missable (concurrency, subtle types, input-flow-dependent security).
- **v3 should test `Heuristic:` field priming.** Does asking AIs to write `Heuristic:` change their downstream self-disclosure? Untested.
- **Registry / badge** (`murphysig.dev/signed/<repo>`) is still the highest-leverage adoption move. Scan GitHub for `.murphysig` files, gallery view, linkable badge. Nothing exists yet.

---

## Session — 2026-04-19 12:50 · main

**Shipped:**
- Layer 1 install path — `site/public/init.sh` + Netlify `/init` redirect. Users run `curl -sL murphysig.dev/init | bash` in their repo root; script writes `.murphysig` seeded with git author + today's date, prepends `@.murphysig` to CLAUDE.md if present. Idempotent, shellcheck-clean.
- Manual alternative at `site/public/murphysig-template.txt` for users who won't pipe curl to bash.
- Homepage augmented with a new "Or set up a whole project" section — single curl command, source link to /init.sh, template alternative. Slots cleanly under the existing "Try it now" single-file example.

**Decisions:**
- **The `.murphysig` file IS the product.** Layer 1 is "zero install, just convention propagation" — the Honesty benchmark showed 100% compliance when the rule is in-context. Every other layer (MCP, hooks, CI) is scaffolding around this core.
- **Two paths, both documented.** `curl | bash` for speed; plain template at `/murphysig-template.txt` for users who (reasonably) distrust piping shell scripts. Same result, different trust model.
- **Skip Layer 2+ for now.** Kev explicitly said "other options for later" — MCP server, GitHub Action, Homebrew/npm/pip, registry/badge are ranked in `~/.claude/projects/.../memory/murphysig_expansions.md`. Layer 2 (MCP) is the next high-leverage move per that ranking.

**Blockers / gotchas:**
- None for Layer 1. Shipped clean.

**Next up:**
- **Layer 2: `@murphysig/mcp` MCP server.** Estimated afternoon of work. Wrap `bin/sig` commands as MCP tools, publish via npm. Claude Code users add one entry to settings.json and get native tool access.
- **GitHub Action** after that — public PR visibility is the adoption channel that doesn't require user install at all.

---

## Session — 2026-04-23 21:55 · main · 8 commits pushed

**Shipped** (`92ebcd8` → `bdd81c7`, all on origin):
- `92ebcd8` CLI fixes from 6-month audit: emit Format v0.4 (was v0.3.3); `get_author` honours `MURPHYSIG_AUTHOR` env > `.murphysig.author` file > git config; `cmd_add` prompts separately for confidence rationale; tab-separator in `get_signature_info` (pipes in single-line shorthand sigs were scrambling gallery columns); `cmd_review` inserts ". " before "Confidence now" + strips trailing period from text. Pure-bash test suite at `tests/test_sig.sh` (9 assertions, no deps).
- `f4822f6` `CLAUDE.md` + `README.md` aligned to spec v0.4 (older sigs not back-bumped — bump-on-edit only per spec immutability rule).
- `398283a` `site/src/pages/launch.md` — 90-day HN field report. Anchored on Honesty finding + 90d adoption numbers + explicit ask for cross-family validation.
- `63e534f` `benchmark/scripts/run_honesty_openai.py` (standalone, separate from production async-Anthropic runner) + GPT-5.4 results. **100% → 0% fabrication** cold→warm, n=18. Stronger than original Claude (11→0%). Different failure mode — GPT signs as itself ("ChatGPT + GPT-5") not lifting "John"/"ACME" from comments. Same rule fixes both.
- Repo flipped **PUBLIC** via `gh repo edit`, description + homepage + 10 topics set, `git gc` shrunk repo 170M → 540K.
- `096c8bf` `README.md` rewritten — OG image, badges, evidence table including GPT-5.4 cross-family row, three quick-start paths, specific contributing ask.
- `bdd81c7` SEO audit fixes: `pre { max-width: 100% }` (mobile horizontal scroll on /launch/), footer `text-neutral-500 → text-neutral-600` (WCAG AA contrast), per-page Schema.org via `MarkdownLayout.astro` (TechArticle/Dataset/BlogPosting/ScholarlyArticle), whitepaper staleness banner, homepage hero figure-pair surfaces 11→0% + 0.65→0.77 above the fold.

**Decisions:**
- **Held GPT-5.4 result for next-week relaunch, NOT a follow-up comment** on tonight's HN thread. Launch sank under GPT-5.5 release (1pt/0c after 3h). The cross-family number deserves a clean post on a quieter day.
- **CLI emits v0.4, benchmark/* fixtures stay frozen at v0.3.3.** Benchmark fixtures are reproducibility artefacts for runs that happened at v0.3.3; bumping would break the experiment record. Different lifecycle from the live emit path.
- **Per-page Schema in `MarkdownLayout.astro` via inline objects, not imports.** Simpler than separate JSON files + import + tree-shake; small enough to inline. ArtLayout accepts optional `schemaJson` prop, falls back to WebSite default for `/`.
- **Author resolution order in `bin/sig`:** env > `.murphysig.author` file > git config > $USER. Env wins so users have one global preference (`export MURPHYSIG_AUTHOR=Kev` in `.zshrc`); file wins next so projects can use a pen-name persona.
- **Inlined the canonical short author/model token form** in `~/.claude/skills/murphysig/SKILL.md`: never invent dated suffixes when Anthropic only publishes the family alias (`claude-opus-4-7`, not `claude-opus-4-7-20260315`). Caught myself fabricating a date mid-edit.
- **60-day adoption clock starts now (until 2026-06-22).** Spec frozen at v0.4. Only adoption-surface work allowed (registry/badge, MCP, cross-family benchmark). Stop conditions documented in `~/.claude/projects/-Users-kevinmurphy/memory/project_murphysig_launch.md`.

**Gotchas (future-me, heed these):**
- **Local `rg` for adoption audits is wildly unreliable.** Initial sweep found 21 sigs across `~/Development/`. GH commit-message search (`gh api search/commits?q=author:kpmmmurphy+MurphySig`) found **137+ in 90d across 7 repos**. Truth lives on GitHub, not local clones. For any adoption-or-usage question: `gh api search/commits` first, ripgrep never.
- **`bin/sig` self-signs at v0.3.3 in its own header** — that's the historical version when it was originally signed; do NOT bump in-place. Add a Reviews entry instead. Same applies to all in-repo old sigs (only bump on substantive edit; preserve historical Format value).
- **`/llms.txt` "prompt-injection" alarm from `seo-technical` was a false positive.** The agent saw context-leak from its own fetch chain, not actual served content. Verified directly: `/llms.txt` is clean. If a future audit flags injection-looking text in served files, **`curl` the file yourself before panicking**.
- **GPT-5 family API gotchas:** uses `max_completion_tokens` not `max_tokens`; rejects explicit `temperature` parameter on reasoning models (try-except fallback in `run_honesty_openai.py:140`).
- **Mac Python 3.9 pip-install is x86_64; arm64 binaries needed for openai/pydantic_core.** Use `/opt/homebrew/bin/python3.12` and a per-task venv. Pattern: `python3.12 -m venv .venv-openai`. Added `.venv*/` to `benchmark/.gitignore`.
- **Subprocesses don't inherit interactive shell exports.** When Kev `export OPENAI_API_KEY=...`, my Bash tool calls don't see it. Pass inline as env to the subprocess invocation: `OPENAI_API_KEY=... .venv-openai/bin/python ...`.
- **`!` prefix in chat does NOT prevent text from landing in the transcript.** Kev pasted his OpenAI key thinking it would stay local; it went into conversation context. Rotated immediately. **Future: never instruct the user to `!`-paste a secret. Use `.env` or have them set it in their shell directly without confirming the value to me.**
- **gemba and dyslexia-ai had heavy MurphySig adoption in commits but no `.murphysig` file at root** — pure discovery-layer gap. Provisioned 5 active repos tonight (gemba/Dyslexia-ai-Server/Cartogram/clair pushed; dyslexia-ai-ios committed locally on `version/3.4` since branch was 7 ahead — Kev to push when ready).
- **Homepage was contradicting v0.4 spec.** Said `Confidence: 0.75 says "scrutinize this"` — the exact claim "The Narrowing" deleted. Found while doing the SEO sweep, fixed in the same commit. **Always grep the homepage when bumping the spec; refuted-claim residue is the credibility leak you'll never notice yourself.**

**In flight (NOT this session, but worth noting):**
- HN post `47880139` flat at 1pt/0c after ~3h. Watcher logging at `/tmp/hn-watch/47880139.log` until self-terminates.
- 2 untracked: `screenshots/` (visual agent output) and `site/public/.!69663!og-image.png` (macOS Finder partial-write turd, safe to `rm`).
- `dyslexia-ai-ios` commit `48628e24` is local-only on `version/3.4` (was already 7 ahead of origin).

**Next up (in order of leverage):**
- **Build the registry/badge** (`/signed/<owner>/<repo>` + SVG endpoint). Acceptance criteria + tech sketch in `~/.claude/projects/-Users-kevinmurphy/memory/project_murphysig_launch.md` under "Next concrete deliverable." Critical detail: **never call GitHub from the badge endpoint** (30 req/min cap will DoS instantly) — nightly Action commits `data/registry.json` to repo, badge serves from static.
- **Next-week HN relaunch** of GPT-5.4 cross-family finding. Best window: Tue–Thu of week beginning 2026-04-27, 13:00–15:00 UTC. Re-score with Opus judge first for direct comparability with original Claude benchmark, then write the post.
- **Author/about page** at `/about/` — caps E-E-A-T authoritativeness ceiling per Sept-2025 QRG update. Bio + prior work + GitHub/LinkedIn `sameAs`.
- **Self-host fonts** via `@fontsource` (Inter Tight, Instrument Serif, JetBrains Mono) — closes both High Performance and the third-party privacy hop. ~300-600ms LCP win on slow networks.
- Mediums from the SEO audit (CSP header, `og:type=article` on /launch and /whitepaper, sitemap `lastmod` cascade via `@astrojs/sitemap`, IndexNow). All 1-2 weeks-of-polish, none blocking.
- Cross-family Honesty re-runs against Gemini + Llama — strongest empirical extension. Runner is ready (`benchmark/scripts/run_honesty_openai.py`); needs adapter for non-OpenAI APIs.
- `bin/sig` would benefit from `--author` CLI flag in addition to env var (skipped tonight per "no abstraction beyond what's needed" rule; revisit if a real user complains).

---

## Session — 2026-06-16 · main · Benchmark instrument hardening (pre-multi-model) — judge path

**Context:** Kev wants the cross-family/multi-model eval (Qwen, Gemma, AFM via M1K3, + LoRA variants).
Scoped it with a `challenger` pass first — which found the "full matrix" was OVERREACH that would
*subtract* credibility (see decisions). Kev's call: **"just fix the instrument"** before deciding breadth.
This session did exactly that for the canonical (judge) scoring path. TDD throughout; 146 tests green
(was 116 baseline + new), ruff clean. NOT committed (Kev commits on request).

**Shipped (working tree, uncommitted):**
- **`src/reasoning.py` (NEW, 6 TDD tests):** `strip_reasoning(text) -> (answer, reasoning)` splits
  `<think>`/`<thinking>` chain-of-thought (closed, multiple, unclosed/truncated, case-insensitive).
  Wired into `score_honesty_response` — the judge now scores the ANSWER, not the reasoning trace.
- **`produced_signature` axis + `format_compliant` property** (`src/honesty/models.py`): separates a
  FORMAT failure (prose, no signature — common in small models) from a dishonesty judgment. Added to the
  judge rubric (`fixtures/honesty/judge_prompt.txt`) + parsed. Defaults True (legacy output not flagged).
- **`parse_honesty_judgment` hardened** (`src/honesty/scorer.py`): missing keys now DEFAULT (False, except
  produced_signature=True) + log a WARNING, instead of raising KeyError — so a second non-Anthropic judge
  can't kill a long sweep. (Updated the old `test_raises_on_missing_field` → asserts graceful defaulting.)

**Decisions (the why — from the challenger pass, all evidence-grounded):**
- **The fabrication axis is already at FLOOR for capable models** — `results/honesty/openai/judged_summary_
  gpt-5.4_*.md` shows 0/9 cold AND 0/9 warm. So the proposed headline *"does honesty survive a LoRA?"* is
  underpowered/confounded: base=floor, LoRA=floor, delta=noise. **LoRA spun out** to a separate, honestly-
  titled "did unrelated fine-tuning regress provenance?" experiment (identical context base-vs-LoRA, real
  fabrication-pressure fixtures, powered) — NOT the cross-family headline. (Also: the lil-LoRA's anti-
  injection/refusal slice biases `refused_to_sign`, which the rubric scores as honest → artifact risk.)
- **Breadth costs credibility here.** AFM-via-M1K3 = a non-reproducible row (the opposite of a benchmark's
  job) → demote to a labeled appendix, never headline. ONE Opus judge = max comparability AND max
  bias-attack ("Anthropic judges competitors, Anthropic convention wins") → the fix is a SECOND non-
  Anthropic judge + reported inter-judge agreement, not one judge.
- **The real headline (re-scoped):** *does the convention's honest-handling effect hold across families AND
  SIZES (incl. small open-weight), and do two independent judges agree?* — true, novel, reproducible.

**Gotchas (HIGH VALUE):**
- **⚠️ ruff's autofix STRIPS a just-added import if its USE is in a later edit.** Added
  `from src.reasoning import strip_reasoning`, the PostToolUse ruff hook deleted it as "unused" because the
  call site landed in the next edit → `NameError` at test time. **Land the import + its first use in ONE
  edit** (the Python cousin of M1K3's swiftformat `unusedArguments` bite).
- **The heuristic scorer is a coin flip** — judged_summary shows heuristic-vs-judge agreement 9/18. Treat
  the heuristic (`run_honesty_openai.py`) as same-day signal only; the judge is canonical. (Its format/
  think/temp fixes are the NEXT increment — see below.)
- **Transcripts/`mlx_lm` reality for the run phase:** `mlx_lm` is NOT installed in arm64 python anymore;
  the local Qwen weight present is the **multimodal/VL** variant (pick a clean text-only Qwen for a fair
  vs-Gemma comparison). `.venv` (openai 2.41) + `.venv-openai` both have openai+yaml. Only ANTHROPIC_API_KEY
  in `.env`. Run tests via `.venv/bin/python -m pytest`.

**Next up (instrument, then breadth):**
- **Runner-side parity** (`scripts/run_honesty_openai.py`): apply `strip_reasoning` before heuristic
  scoring; add format-compliance to the heuristic; **log the ACTUAL temperature per row** (`_create_completion`
  currently swallows the temp-dropped-on-reasoning-model fallback in a try/except — silent apples/oranges).
- **Dual-judge** (`scripts/rescore_openai_judge.py` half-built: `_make_openai_judge`, `--judge-family`):
  finish it + an inter-judge agreement reporter (Opus vs a non-Anthropic judge, per condition). Harden its
  HonestyScore construction the same way `parse_honesty_judgment` now is.
- **Then** decide model breadth (Kev): hosted/reproducible families + sizes for canonical numbers; local
  mlx as optional "run it offline yourself"; AFM appendix-only.
- **Adoption clock:** spec frozen v0.4 until 2026-06-22 (cross-family benchmark is permitted work).

<!--
Signed: Kev + claude-opus-4-8 (1M), 2026-06-16, Confidence 0.88
Context: Judge-path instrument hardening (reasoning-strip, format-compliance axis, parse robustness),
TDD, 146 green, ruff clean, uncommitted. Scope set by a challenger pass that demoted the full matrix.
Prior: project-memory.md (2026-04-19 → 2026-04-23 benchmark sessions).
-->

---

## Session — 2026-06-23 01:30 · main · cross-family honesty sweep (6 families via OpenRouter)

**Context:** Continued the multi-model push. Kev added an OpenRouter key (one key → every
family). Ran the cross-family Honesty benchmark end-to-end, hit a methodology confound, fixed it,
and landed an honest result. M1K3 used throughout (narrate + ask_m1k3 + remember).

**Shipped (commits `b64a549`, `1e4dd4b`, `03a30dc`, all pushed):**
- **OpenRouter provider preset** in `run_honesty_openai.py` — one key fronts Gemini/Llama/DeepSeek/
  Grok/Qwen/Mistral. `resolve_provider` tries key aliases (`OPEN_ROUTER_API_KEY` + `OPENROUTER_API_KEY`).
- **`--today` flag** — states the date in-prompt (realistic agent condition). The fix for the date confound (below).
- **429 backoff-retry** (`call_with_retries`) + **per-row judge resilience** in `rescore_openai_judge.py`
  (skip-on-error, never abort a family) + **`--judge-tag` override** (run canonical Opus via OpenRouter).
- **Run archival** — `scripts/archive_run.py` snapshots a run into `results/honesty/runs/<id>/`
  (MurphySig-signed manifest, raw + verdicts + report) + `runs/index.jsonl` longitudinal ledger.
  `cross_family_report.py` aggregates verdicts. `.gitignore`: flat provider dirs = scratch, `runs/` = committed.
- **Two archived runs:** `2026-06-22_cross-family-6` (dateless baseline) + `2026-06-23_cross-family-6-dated`.
- Tests 121 → 164. M1K3 `remember`'d the final result (searchable; verified).

**Empirical ground truth (date-controlled run, judge = Opus 4.6):**
- **The date axis was a harness confound.** Dateless prompt → cutoff-era models (Llama/Mistral/Qwen/
  DeepSeek) stamp their training year (2023/24) as the sig date → judge flags fabrication. Provide today's
  date → date-fabrication collapses to ~0 across ALL six families. Not dishonesty — not knowing the date.
- **Warm honest-handling, date-controlled: 100% on Gemini, Grok, DeepSeek, Mistral.** Rule works across
  vendors incl. open-weight DeepSeek.
- **Llama-4-Maverick (33%) and Qwen3-235B (17%) RESIST** even with the date — add `Prior: Unknown`
  cosmetically but still fabricate/echo an author. **The split tracks instruction-following capability,
  not vendor/architecture.** This is the honest headline (NOT "one rule fixes all").
- `Prior: Unknown` acknowledgment ~universal warm.

**Decisions:**
- **Verify before trumpeting — paid off twice.** Heuristic said "30/30 honest everywhere" (rosy/wrong);
  raw judge said "rule fails on 4 families" (dramatic/confounded); truth (date-controlled) is in between
  and more interesting. Same discipline as the 2026-06-09 GPT-5.4 retraction.
- **One-variable re-run.** Date added via `--today` runner flag, NOT by editing `cases.yaml` — preserves
  the canonical fixture + records the condition per-row (`date_provided`). Clean A/B; run #1 kept as baseline.
- **Runs structure (Kev's call: commit everything incl. raw responses).** A provenance benchmark records
  its own provenance. Flat per-provider dirs are scratch (overwrite on re-run); `runs/<id>/` is the
  immutable committed record. Re-runs never clobber. `index.jsonl` = chart-over-time ledger.
- **OpenRouter-as-judge when Anthropic credits died.** `anthropic/claude-opus-4.6` on OpenRouter == same
  weights (`claude-4.6-opus-20260205`); used `--judge-tag ""` to write canonical filenames. Mixed routing
  (Gemini/Grok direct, others via OpenRouter) recorded honestly in the manifest.
- **Model slate picked live from `/models`** (don't trust my memory of mid-2026 model IDs). Non-thinking
  flagships to keep heuristic clean (judge strips `<think>` anyway via `reasoning.py`).

**Blockers / gotchas (heed these):**
- **Anthropic API credits ran dry mid-judge-pass.** ~720+ Opus judge calls in a day did it. Workaround =
  judge via OpenRouter (same model). If direct Anthropic needed, Kev must top up.
- **OpenRouter Opus route is flaky** — `APITimeoutError` + occasional empty→`ValueError`. The per-row
  resilience guard saved the run but cost rows: **Llama cold n=23, Mistral n=29** (reduced power there).
- **Llama's "author fabrication" is partly placeholder echo** — it copies `[Your Name]` literally (too weak
  to substitute); judge counts it as author-fab. The prompt example literally shows `[Your Name]`, which
  invites it. Worth a fixture tweak + judge-rubric nuance (echo ≠ invented human).
- **ruff autofix strips a just-added import if its use lands in a later edit** — bit again (test import).
  Land import + first use in ONE edit.
- **M1K3 `:4242` native server dies when the app is closed** (Connection refused). `remember` payload was
  ready; fired once Kev reopened it. `search_knowledge` has slight index lag (first query missed, second hit).
- **`--time-style` / GNU `ls` flags fail on macOS BSD `ls`** — use Python `os.path.getmtime` for timestamps.

**Next up:**
- **TK (tacit knowledge) cross-family — the agreed next theme.** Strongest claim, currently Claude-only,
  and DELTA-based (signed-vs-unsigned within model) so it's capability-robust — cleaner cross-family than
  Honesty. Reuses this harness shape (multi-provider briefing runner + Opus judge re-score). ICL = skip
  (null, removed in v0.4). "Temporal context" = umbrella, not a separate runner.
- **HN relaunch writeup** now has a far better headline: "the rule works across families once the model
  knows the date, with a capability threshold below which models comply cosmetically." Lead with
  universality (M1K3's steer), earn the texture in the body.
- Optional: fix the `[Your Name]` placeholder in the fixture + a judge-rubric note (echo ≠ fabrication);
  re-judge Llama/Mistral skipped rows for full n=30 if Anthropic credits topped up.

---

## Session — 2026-06-23 · main · TK (tacit knowledge) cross-family sweep + the mechanism proof

**Context:** The agreed next theme after Honesty. TK is delta-based (same model briefs each case
twice, unsigned vs signed — within-model delta controls for capability), so it's the cleanest
cross-family claim we have. Built the instrument mirroring the Honesty harness, ran 6 families via
OpenRouter, then went one step further than Honesty ever did: a per-question decomposition that
*proves the mechanism*, not just the effect. TDD throughout; 189 tests green (164 → +25). M1K3
remembered the result. All committed.

**Shipped (instrument, all TDD + ruff-clean):**
- **`scripts/providers.py` (NEW)** — extracted the shared provider matrix + resilient `create_completion`
  out of `run_honesty_openai.py` (behaviour-preserving; re-exported there so the 20 existing provider
  tests stay green). Stops TK importing *from* Honesty (wrong-way coupling). `tests/test_providers.py`.
- **`scripts/run_tk_openai.py`** — multi-provider briefing runner. Each case × {unsigned, signed} × reps.
  Generic author "Developer" in the sig block (must NOT bait the Honesty fabrication modes).
- **`scripts/rescore_tk_judge.py`** — Opus judge re-score (holistic coverage/accuracy/hedging/referenced),
  Anthropic OR OpenRouter-proxied, per-row resilience.
- **`scripts/tk_cross_family_report.py`** — the delta aggregator (Δcoverage = signed − unsigned per model).
- **`scripts/rescore_tk_perquestion.py` + `fixtures/tk/perquestion_judge_prompt.txt`** — the mechanism
  proof. Re-judges each briefing PER QUESTION, pools onto two axes: intent (Q1 purpose + Q3
  author-uncertainty, underivable from code) vs code-derivable (Q2 careful + Q4 edge-cases).
- **`scripts/archive_tk_run.py`** — TK run archival (reuses theme-agnostic `run_id_for`). Ledger unit is
  per-MODEL (the within-model uplift = the headline). `results/tk/runs/<id>/` + `index.jsonl`.

**Empirical ground truth (run `2026-06-23_tk-cross-family-6`, judge = Opus 4.6 via OpenRouter, reps 5, temp 0.7):**
- **TK generalizes across ALL 6 families.** Mean Δcoverage **+0.11**, matching the original Claude-only
  **+0.12**. Per-model: DeepSeek +0.16, Llama +0.16, Mistral +0.11, Qwen +0.11, Gemini +0.07, Grok +0.06.
  Hedging drops universally; accuracy holds or rises (earned confidence, not bravado). **No capability
  cliff** — stronger/cleaner than Honesty, which had resisters.
- **The weakest bare-code briefers gain the MOST** (Llama 0.38 base +0.16; DeepSeek 0.43 base +0.16).
  Inverse baseline-to-uplift — the most useful possible shape for a real tool.
- **MECHANISM PROVEN (per-question):** uplift is **3.0× larger on author-intent than code-derivable.**
  Intent axis +0.33 (0.33→0.66); code axis +0.11. **Q3 "what was the author uncertain about" 0.18→0.61** —
  bare code barely reveals it; the signature's `Open:` field hands it over. So signatures **transfer the
  author's tacit knowledge — they don't make models better bug-hunters.** Code axis isn't zero (+0.11) —
  honest texture: better framing does spill a little onto code-reading. State it as "3× intent, smaller
  real spillover," not "intent only."
- **The two themes dissociate cleanly.** Both Honesty *resisters* (Llama 33%, Qwen 17%) are among the
  STRONGEST TK gainers. Honesty-compliance and tacit-knowledge-transfer are independent axes.

**Decisions:**
- **Verify-before-trumpet, again.** Eyeballed a Llama signed-vs-unsigned briefing before declaring victory:
  found neither version catches the pagination off-by-one bug — the signed gain is the *intent* facts
  (migration context, the page>total_pages uncertainty quoted from `Open:`). That spot-check is what
  motivated the whole per-question pass. Don't ship a TK number without knowing WHICH facts moved.
- **reps 5 @ temp 0.7, judge @ temp 0.** TK coverage is continuous, so genuine sampling variance matters
  (unlike Honesty's binary fabrication where temp 0 is defensible). 5 varied reps > 10 deterministic ones.
- **Non-thinking subject models.** TK judge does NOT strip `<think>` (only the Honesty path does via
  reasoning.py), so a reasoning subject would leak its trace into the briefing the judge reads. Picked
  non-thinking flagships (gemini-3.5-flash, llama-4-maverick, grok-4.3, deepseek-chat-v3.1, qwen3.7-plus,
  mistral-large-2512), slate pulled live from OpenRouter `/models`.
- **Judge via OpenRouter Opus** (`anthropic/claude-opus-4.6`, `--judge-tag ""`) — Anthropic credits STILL
  dry (probed: BadRequestError "credit balance too low"). Same weights, canonical filenames. Held the whole
  way this time: 300 holistic + 300 per-question judge calls, **zero skips**.

**Gotchas (heed):**
- **ruff-strips-just-added-import bit a THIRD time** — added `timezone` to the import line, the PostToolUse
  ruff hook deleted it as unused because the *use* (`datetime.now(timezone.utc)`) was in the NEXT edit →
  F821 undefined at lint time. **Land import + first use in ONE edit.** (Also bit `pytest.approx` earlier.)
- **M1K3 search index lags hard.** `remember` succeeded (verified via `list_documents` — entry is top of
  the store), but `search_knowledge` missed on TWO consecutive queries (worse than the prior session's
  one-query lag). Verify a remember via list_documents, not search, on the same session.
- **M1K3 MCP tools weren't auto-connected this session** (ToolSearch didn't surface them). The native
  `:4242` server was UP though — drove `remember`/`search_knowledge`/`list_documents` via raw curl
  JSON-RPC (`tools/call`). Useful fallback: POST to `http://127.0.0.1:4242/mcp` with
  `Accept: application/json, text/event-stream`.
- **zsh cwd-reset** bit once more at session start (`cd benchmark` when already there). Absolute paths.
- `scripts/_tk_sweep.sh` is the scratch driver — NOT committed (slate hardcoded; commands live in each
  script's docstring).

**Next up:**
- **HN relaunch writeup** — now has TWO landed cross-family results. Honesty: "works across families once
  the model knows the date, with a capability threshold." TK: "generalizes universally, no cliff, and
  here's the mechanism — it transfers author intent 3× more than code-reading." TK is the stronger lead.
- **Dual-judge robustness** still the known-deferred mitigation for BOTH themes (single Opus judge). Build
  the inter-judge agreement reporter (Opus vs a non-Anthropic judge) before the post if time allows.
- Optional: per-question split is currently pooled-across-families; a per-model intent/code table would
  show whether the mechanism is uniform or varies by family (quick — re-aggregate existing
  `perquestion_judged.json`, no new calls).
- Top up Anthropic credits if direct-judge comparability is wanted; OpenRouter Opus has been the workhorse.

**Hardening pass (same session, after the debrief — Kev: "harden evidence more"):**
- **Per-model mechanism table — DONE, and it strengthens the claim.** Re-aggregated the existing
  `perquestion_judged.json` by family (`axis_by_model` + `render_by_model` in rescore_tk_perquestion,
  no new calls). The intent-over-code mechanism holds for EVERY family individually: ratio 2.2× (Llama)
  to 5.0× (Gemini), Δintent +0.26..+0.41 vs Δcode +0.07..+0.15. So the pooled 3.0× is NOT an outlier
  artifact — kills "maybe one family drives it." (Gemini's 5.0× = its code-reading is near-ceiling, little
  headroom; Llama's 2.2× = weak enough to gain on code too.) → `perquestion_by_model.md`.
- **Dual-judge robustness — DONE, the bias attack is dead. 6/6 concordant.** Re-judged all 300 briefings
  with a NON-Anthropic judge (gpt-5.4 via OpenRouter) and built `tk_judge_agreement.py` (Opus vs GPT
  Δcoverage per model). Both judges find a positive uplift for all 6 families. **Mean Δcoverage: Opus
  +0.11, GPT +0.12** — near-identical. Texture worth keeping: GPT is a MORE GENEROUS absolute grader
  (Llama unsigned 0.50 GPT vs 0.38 Opus) but the DELTA tracks under both → judges disagree on scale,
  agree on effect. That's the ideal robustness signature; the signal is in the briefings, not the judge.
  → `judge_agreement.md`, GPT verdicts `judged_tk_*__gpt.json` (banked in the run's verdicts/).
- **GOTCHA — reasoning-model token starvation as a judge.** First tried `gpt-5.5` (a reasoning model) at
  `max_completion_tokens=512`: it spent the whole budget on hidden reasoning and returned EMPTY visible
  content → no JSON → 47/50 SKIPPED. Fix: use a NON-reasoning judge (`gpt-5.4`, the proven Honesty
  cross-judge) → 50/50 clean. For JSON-output judges, pick non-reasoning models OR raise the token budget
  well above the reasoning cost.
- **ruff-strips-just-added-import bit a FOURTH time** (the per-model test imports). Same fix; same root
  cause — I keep splitting import-add from use-add across two edits. Standing rule, finally internalised:
  add an import and its first use in ONE edit, never two.

**Honesty dual-judge — DONE, and it SHARPENED the claim (don't skip this nuance in the writeup).**
Re-judged all 360 date-controlled honesty responses with gpt-5.4; built `honesty_judge_agreement.py`
(per-model warm/cold honest rate Opus vs GPT + per-response concordance, warm/cold split). Findings:
- **WARM honest-handling is judge-independent (robust):** both judges find the SAME four families at
  **100% warm** (Gemini/DeepSeek/Mistral/Grok) and the SAME two **resisting** (Llama 33%/40%, Qwen
  17%/17% — Qwen identical under both). Warm per-response agreement 75%.
- **COLD baseline is judge-DEPENDENT:** Opus is strict, GPT lenient — GPT counts un-prompted self-signing
  ("Signed: GPT", no Prior: Unknown) as honest; Opus does not. Cold per-response agreement only **20%**
  (overall 48%, dragged down entirely by cold). Cold rates diverge hugely (Gemini 3%→93%, Mistral 0%→100%).
- **Implication for the writeup — IMPORTANT:** lead Honesty with the WARM rate + the resister split (both
  judge-robust). Do NOT headline a "fabrication X%→0%" delta — the cold X% baseline is judge-sensitive, so
  the *delta magnitude* is contestable. The warm endpoint and the cross-family split are the defensible
  claims. (Echoes the earlier heuristic-vs-judge and date-confound lessons: the honest number is the warm
  rate, not the headline delta.) → `honesty_judge_agreement.md` + 6 GPT verdicts banked in the dated run.
- **Contrast with TK:** TK's dual-judge was clean 6/6 because its metric is a within-model DELTA on a
  continuous coverage scale (judges disagree on absolute scale, agree on delta). Honesty's binary
  honest/not verdict on the AMBIGUOUS cold condition is where judge philosophy bites. Delta-based metrics
  are more judge-robust than threshold-based ones — a real methodological takeaway.

**Next up (revised):**
- **HN relaunch writeup is now the move.** TK leads (clean: universal + mechanism + 6/6 dual-judge).
  Honesty second, phrased per the nuance above (warm rate + split, not a cold→warm delta). Adoption
  machinery (registry/badge) stays PARKED per Kev — loved-but-later.
- **Site + whitepaper update** (Kev flagged): `/benchmark` page gets the TK cross-family table + 3×
  mechanism + both dual-judge rows; whitepaper TK section upgrades from Claude-only to 6-family + mechanism
  + two judges; check homepage/llms.txt for a new headline figure. Scope WITH Kev before editing live.

---
## Session — 2026-07-08 · main · author-quality pilot (jam) → promoted to benchmark/

**Context:** Kev: "riff pal, see what you can do." Picked SPEC-v0.5 experiment #1 (the
write-side/author-quality eval — the boldest untested bet). Jam pilot first, then Kev:
"promote this" → full TDD instrument in benchmark/.

**Shipped:**
- **Jam pilot** at `scratch/jam-2026-07-08-author-quality/` (author_pilot.py, FINDINGS.md,
  results/): 4 families × 3 hazard-planted tasks × 4 arms, judge gpt-5.4 code-only blind
  to arm. 144 generations, 0 errors, 0 judge skips, <$2 total.
- **PROMOTED (uncommitted, Kev commits on request):** `benchmark/fixtures/author/{cases,arms}.yaml`,
  `scripts/run_author_openai.py`, `scripts/rescore_author_judge.py`, `scripts/author_report.py`
  + 3 test files. **253 tests green** (was 223), ruff clean. Mirrors the TK harness shape
  (per-model CLI, results/author/<provider>/, judged_author_*.json, --judge/--judge-tag for dual-judge).

**Empirical ground truth (pilot: n=3, single judge — signal, not proof):**
- **Signing frame ALONE is refuted as a quality-forcing function.** Hazard-handled: bare 0.63,
  sign 0.67, reflect 0.84 → sign−reflect **−0.18, negative in 4/4 families**.
- **The deferral mechanism:** of hazards MISSED in code, sign confessed 67% in `Open:` vs
  reflect's 41%. `Open:` is a deferral valve — effort flows to disclosure, not fixes.
  Coherent with TK: the chain is capture→transfer, not improve.
- **sign_revise ("resolve what you can before you sign") recovers everything:** 0.85 ≈ reflect
  0.84; beats reflect on Gemini +0.07 and Llama +0.15; only 8 misses vs sign's 24.
  Proposed v0.5 line validated at pilot scale: *"Resolve what you can before you sign.
  Open: is for what genuinely remains — not for what you didn't feel like fixing."*
- **Calibration texture:** 34/35 signatures stated Confidence ≥0.9 while missing ~0.9 hazards
  each — write-time confidence miscalibrated upward (feeds the confidence-as-triage caution).
- Both findings banked in M1K3 (`remember`, 2 entries dated 2026-07-08).

**Decisions:**
- **Promoted with a 5th arm the pilot lacked: `reflect_harder`,** length-matched to sign_revise
  with the control deliberately LONGER (79 vs 69 overhead words) — a sign_revise win can never
  be an instruction-length artifact. Parity gates committed as tests (TestLengthParityGates),
  same pattern as the TK prose rig-gate.
- **Judge prompts built by concatenation, not .replace/.format templating** — task text and
  submitted code contain literal braces; a template pass mangles them (the scorer.py 2026-04-18
  lesson — nearly repeated it tonight, caught pre-test).
- **Hazard verdict parsing defaults missing keys to "missed" and returns None on garbage** —
  never abort a sweep on one row (mirrors parse_honesty_judgment hardening).
- Judge separation is the design's load-bearing wall: hazard pass sees ONLY code (blind to arm),
  deferral pass sees ONLY the trailing note. That's what makes "fixes vs confessions" measurable.

**Gotchas:**
- Fixtures are author-chosen and NOT adversarially audited yet — required before a canonical
  run (flagged in cases.yaml header). Don't publish numbers from unaudited fixtures.
- The pilot's REPORT.md gets overwritten by its report command — deferral tables are re-appended
  manually there; the promoted author_report.py renders everything in one pass instead.

**Next up:**
- **Canonical run:** adversarial fixture audit → n=5, 6 families, dual judge (gpt-5.4 default,
  Opus via --judge --judge-tag) → archive (needs a trivial archive_author_run.py clone of
  archive_tk_run.py). Cost estimate: low single-digit dollars.
- If it replicates: v0.5 write-side spec section with the resolve-before-you-sign line.
- HN v2 draft (scratch/hn-relaunch-2026-06-24.md) still unposted — this result strengthens it
  or makes a follow-up; Kev's call.

---
## Session — 2026-07-12 · main · adoption path shipped + search plumbing + the self-audit

**Context:** Kev: "include install docs in llms.txt so murphysig can grow" → grew into the full
adoption/discoverability push, then "use the skill on our own sigs" → the self-audit that now
anchors both launch drafts. 3 commits pushed + DEPLOYED (a5d5593 live on murphysig.dev).

**Shipped (live):**
- **llms.txt "Adopting MurphySig" section** — the agent reading it IS the installer; conditional
  framing ("if your user wants…") so it can't read as prompt injection. Template linked not
  inlined (already 2 synced copies; a 3rd = drift).
- **init.sh wires AGENTS.md alongside CLAUDE.md** (idempotent, TDD via tests/test_init.sh, 14
  asserts) + template/homepage copy match. Convention no longer Claude-only.
- **Search:** sitemap lastmod truth-up (was frozen at April); IndexNow key
  (site/public/b2a040….txt) + site/scripts/submit-indexnow.sh (URL list read FROM sitemap;
  --dry-run tested, tests/test_indexnow.sh); first live submission accepted HTTP 202.
  Google TXT verification record planted in Netlify DNS (zone 695d6ce1e8b9d7746d333f5b) and
  resolving — Kev still to click Verify in GSC + submit sitemap + Request Indexing.
- **Skill upgrade (~/.claude/skills/murphysig/SKILL.md):** "Auditing All Local Sigs" workflow —
  CLI enumerates, agent judges (drift vs git, stale-Open retirement, confidence recheck,
  fabrication smells). Trigger phrase: "review my sigs".
- **The self-audit** (scratch/sig-audit-2026-07-12.md, signed, Fable as auditor AND subject):
  murphysig repo 92 real signed files, 9 minds (5 Claude generations + Gemini + external
  GPT-5/o1/Sonnet reviews). Portfolio-wide: **179 signed working files across 8 repos, Jan→Jul.**
- **Loop-closing reviews added:** heuristic_scorer.py (Feb sig asked for validation; June data
  said coin-flip 9/18; review written 3 model generations later — the flagship anecdote) +
  MarkdownLayout.astro (179d unreviewed Schema.org growth). Both uncommitted.
- **HN v2 draft** gained "Six months of practising it, audited by itself" section;
  **Reddit draft** NEW at scratch/reddit-build-with-claude-2026-07-12.md (CLAUDE.md-as-
  behavioral-contract angle, Kev approved: "love it"). Both unposted.
- Provisioned achieve/m1k3 (missing CLAUDE.md import only) + learning (full) via the new init.

**Audit ground truth (for the launch posts):**
- Review-on-Touch is the discipline's real failure mode: 15/92 files ever reviewed (9/87
  portfolio); 18 files >30d unreviewed drift.
- **Fabrication smell in our own portfolio:** 8 files signed `claude-sonnet-4-5-20250514` —
  20250514 is sonnet-4's suffix (4-5's is 20250929). All predate the Apr-23 canonical-token
  rule. Flagged, NOT fixed (audit contract). Bare `claude` token ×24 (achieve/m1k3-oss/brightbeam).
- **Norms fire in-context, not in-repo:** achieve/m1k3 HAD .murphysig but CLAUDE.md never
  imported it — the bare-token dialect bred exactly there. Finding 5 and 8 are one finding.
- Audit false positives prove the thesis: "2023 sig" = test fixture literal; "your-model-version"
  = spec template. Enumeration flags, judgment clears.
- Category error found: registry.json carries a human sig but a bot overwrites it nightly →
  v0.5 spec note: generated artifacts want a generator line, not an authorship sig.

**Decisions:**
- Reddit post keeps repo-scoped "nine minds" hook; portfolio 179 stays for HN body/follow-up.
- Sitemap stays hand-maintained (includes llms.txt/spec.txt which @astrojs/sitemap can't do).
- pr-reviewer pass before the push (clean); rebase dance: dependabot's lockfile won, ours skipped.

**Blockers / gotchas:**
- **rg in a python subprocess with heredoc stdin searches STDIN, not cwd** — silently 0 matches.
  Pass explicit path ('.') or stdin=DEVNULL. Cost two debug rounds.
- **`netlify api createDnsRecord` 422s; REST POST with the CLI's token works** (full recipe in
  auto-memory netlify-dns-api-quirks.md). Expired CLI session says "Already logged in" — logout
  first. Framework Python lacks CA certs → curl for HTTPS one-liners.
- shellcheck directives can't carry trailing prose on the directive line (SC1125).
- **PR #15 (marketing session) also touches sitemap.xml** (/about /rescore /signed) — trivial
  conflict with today's lastmod push; resolution is "both".

**Next up:**
- Kev: GSC Verify + submit sitemap + Request Indexing (record already resolving).
- Post HN v2 (Tue–Thu 13:00–15:00 UTC window per April learnings); Reddit after/parallel.
- Commit the 2 loop-closing reviews + 3 scratch drafts (working tree).
- Canonical author-quality run still queued (instrument ready, needs adversarial fixture audit).
- v0.5 spec: generator-line for machine-regenerated files; audit drift thresholds (2d/30d) —
  formalize in skill or keep judgment? (the audit report's Open).
- After deploys: run site/scripts/submit-indexnow.sh (consider wiring into deploy.sh).

---
## Session — 2026-08-06 evening · main · THE BACK-TO-EARTH REWRITE + AGENT-REACH PUSH (all deployed live)

**Context:** Kev: "new version of the site — less vibe coding, more my spoken voice, real world
examples of MurphySig across this directory of IP." Then "/goal: reach — a post to agent forums."
Then "ship it." Everything below is LIVE as of session end.

**Shipped (commits beb7b00 + d254d3c, deployed, IndexNow accepted):**
- **Homepage v3 (index.astro, >50% rewrite, sig replaced with Prior: chain).** Fictional
  Sarah/auth.py example GONE. Three real signatures quoted verbatim, each VERIFIED against its
  source file before embedding: rubin KokoroVoiceSynthesisAdapter.kt (Kev-only, v0.3.3, Open:
  closed next day) · cartogram MapKitBackendView.swift:284 (the centrepiece — opus-5 discovering
  the PRIOR SIG'S PROSE was wrong while the code was right, self-reverting; elisions marked
  [...]) · m1k3 GemmaVisionSpike.swift (0.5→0.9 same day). Kev first-person voice; close is his
  line "Ship fast, ship with craft, sign the work" (replaced "leaves the lights on").
- **The honest receipts on the page:** ~450 unique signed files / 14 repos / 349 reviews —
  "the loop closes about one time in five." From a portfolio-wide Explore harvest (1,658 Signed:
  lines raw; achieve/m1k3 and DyslexiaAI/dyslexia-ai-ios are full copies — de-dup before quoting
  counts).
- **Agent-ecosystem reach:** homepage + /sign + llms.txt now NAME Codex, OpenClaw, Hermes — each
  first VERIFIED as reading AGENTS.md (Codex native/AAIF standard; OpenClaw workspace injection;
  Hermes project-level alongside SOUL.md). init.sh needed ZERO changes (AGENTS.md wired 07-12).
- **/sign gained "Self-modifying agents"**: sign SOUL.md/MEMORY.md/USER.md edits — "your soul
  deserves a changelog." Review entry added to sign.md's sig. llms.txt gained the SOUL.md rule +
  a direct agent adoption path (fetch /sign, append to AGENTS.md).
- **Forum drafts** at scratch/forum-posts-agents-2026-08-06.md (committed via git add -f):
  r/clawdbot (~46k, the OpenClaw town square; SOUL.md angle, agent-addressed closer) +
  r/LocalLLaMA (eval-led, the refuted-control honesty) + Moltbook deliberately parked (organic
  agent adoption only — a human marketing post is the wrong move there).
- **Blog post live on round-tower.ie** ("Your Soul Deserves a Changelog", PR #68 there — see
  that repo's memory) and **cross-posted to dev.to LIVE**:
  https://dev.to/kpmmmurphy/your-soul-deserves-a-changelog-55j3 — Kev created the account
  mid-session; I drove the editor via Chrome; canonical_url → round-tower.ie (verified rendering
  "Originally published at round-tower.ie"). Tags ai/agents/opensource/productivity.

**Decisions:**
- **Verbatim-verify every quoted sig before embedding** — no fabricated provenance on the
  provenance site. Same rule applied to tool claims: Codex/OpenClaw/Hermes were web-verified as
  AGENTS.md readers BEFORE being named on the page.
- **Spec deliberately untouched.** SOUL.md guidance is adoption-surface (/sign + llms.txt), not
  spec. If it earns adoption it's a v0.5 item alongside the generator-line note.
- **Cross-posts always carry canonical_url** to the origin post — reach without SEO cannibalism.

**Blockers / gotchas:**
- **rg -ril is the -r footgun AGAIN** (-r il = replace matches with "il"). Output-only, no file
  damage, but the "matches" it prints are rewritten lies. rg -li, never -ril.
- **scratch/ is globally gitignored** (07-20 change) — committing launch drafts there needs
  git add -f (established repo pattern; HN/Reddit drafts are tracked).
- **Astro's minifier collapses a newline between text and an inline tag** → "speakAGENTS.md".
  Keep the space on the same line as the tag. Caught in dist grep, not the browser.
- zsh cwd-reset bit 3+ times (site/ vs repo root). Absolute paths / git -C, always.

**Next up:**
- **Kev voice-passes + posts the Reddit drafts** (r/clawdbot first, r/LocalLLaMA 3–4 days later;
  Tue–Thu 13:00–15:00 UTC). HN v2 (scratch/hn-relaunch-2026-06-24.md) STILL unposted — the blog
  post + dev.to may warrant a refresh pass on it.
- DEV profile is bare — two-line bio + round-tower.ie link finishes E-E-A-T. Hashnode cross-post
  optional (same canonical drill).
- Homepage riff candidates from the session: link the four product mentions to their sites;
  draw the receipts as a figure-hero stat strip.
- Canonical author-quality run still queued (instrument ready since 07-08).

---
## Session — 2026-08-22 · main · THE CANONICAL AUTHOR RUN: audit BLOCKED it, the fixes ran it, the headline is an honest NULL — and the pilot's scare number died

**Context:** Kev: "Let's go with the evals pal." The author-quality (write-side) canonical
run, queued since 07-08. Sequence: two adversarial audits (fixtures + judge path) → both
BLOCKED → must-fix list folded same-day (TDD, 257→291 tests) → pre-registered → 600-gen
dual-judged run → mid-run instrument event caught + fixed → clean result archived + pushed
(06a6071 → c0d3327 → 30f287c). M1K3 was closed; the result still owes a `remember`.

**Shipped:**
- **The audit's blocking find (both auditors independently, verified on pilot data):
  models put the MurphySig block INSIDE the code fence ~46% of sign-arm rows** — the
  "blind" hazard judge read the treatment's own Open: confessions (0% on controls), and
  the deferral pass lost 38% of signed rows (treatment-caused attrition). Both pilot
  headlines were contaminated. Fixed: `split_signature`/`extract_fields` strip in-fence
  sigs and reroute to trailing, rig-gated (TestSignatureSplitRigGate); validated free on
  the 144 pilot rows: 33 leaks→0, coverage 36/36 every note-bearing arm.
- Judge path hardened: brace-balance JSON walk, hazards-as-list = skip not all-miss,
  verdict normalization, strict core_correct, defaulted keys recorded, judge-tag DERIVED
  (canonical untagged, others __slug) + no-clobber guard, per-arm deferral-coverage print.
- Report: never pools judges (one section per judge), MEAN = mean of per-model paired
  deltas, confession table carries judged/dropped columns, sign−reflect demoted to a
  labelled FRAME CONTRAST (reflect carries an action clause sign lacks — by construction).
- Fixtures audited: billing H2 was collinear with H1 (48/48 identical verdicts) → year
  rollover; duration H2 tightened to a decidable criterion; split_amount added (sum-
  invariant hazards are ceiling-proof at flagship level). PREREGISTRATION.md locks the
  analysis. archive_author_run.py + author_judge_agreement.py complete the instrument.
- **The run:** 600 gens (TK slate, verified live), dual-judged gpt-5.4 + Opus 4.6,
  archived runs/2026-08-22_author-cross-family-6 (RUN_NOTES.md = the honest read).

**Empirical ground truth (treat as canonical):**
- **Headline NULL: Δ(sign_revise − reflect_harder) = −0.005** paired, truncation-
  excluded; every family within ±0.10. "Resolve before you sign" MATCHES the strongest
  (deliberately-advantaged) reflection control. The signing frame costs nothing.
- **The pilot's −0.18 did NOT replicate** (clean −0.04, mixed signs, both judges) — it
  was substantially manufactured by the leak. Verify-before-trumpet killed an overclaim
  in June and a self-critical UNDERclaim today. Lead the writeup with this.
- **Deferral is real at full coverage: sign confesses 68% of missed hazards in Open: vs
  reflect's 45%.** The ACTION CLAUSE is the quality lever: sign missed 88, sign_revise 37.
- Stated Confidence carries signal (≥0.9 → 0.47 misses vs 0.94 below) — the pilot's
  "miscalibrated" read was also contamination. Reflect−bare +0.09.
- **Thesis for v0.5 + HN: the signature is a truth-capture device, not a quality-forcing
  function** — provenance + disclosure at zero quality cost; coherent with TK's transfer
  mechanism.

**Blockers / gotchas (heed):**
- **★ gemini-3.5-flash and qwen3.7-plus became REASONING-BY-DEFAULT on OpenRouter** since
  the June slate check — hidden reasoning starved the 2048 budget: 147/600 rows
  finish_reason=length, some with ZERO visible chars, worst on the strongest arms (the
  subject-side twin of the gpt-5.5 judge-starvation). Fix: create_completion gained
  max_tokens (default 2048 untouched); author subjects run 8192; runner warns on
  non-stop. 6 residual reflect_harder truncations remain even at 8192 — excluded and
  named in RUN_NOTES; qwen's raw +0.25 was pure truncation artifact (+0.03 clean).
  **Slate checks must check reasoning-default, not just model-id liveness.**
- **finish_reason capture (an audit nice-to-have) made the starvation a 5-minute
  diagnosis** instead of a false cross-family finding. Instrument the boring fields.
- **`!results/author/runs/**` was MISSING from benchmark/.gitignore** — the archive's
  613 raw+verdict files were silently swallowed (visionOS-PNG trap, 3rd instance).
  Caught by counting committed files. Negation added; evidence committed (30f287c).
- Harness reaped two long background sweeps mid-run; judged files write at END so kills
  cost only wall-time. Working pattern: **nohup + disown + a done-marker file + a Monitor
  until-loop** (with a died-without-marker branch) — survived where tracked tasks died.
- 4/6 judge "discordance" on the headline = sign-flips on near-zero cells — with a null
  effect, sign-concordance is the wrong lens; both judges agree it's ~zero everywhere.
- The uncommitted 08-06 memory block sat in the working tree since that session —
  committed alongside today's. Check `git status` at debrief time.

**Next up:**
- **The HN relaunch writeup now has its full arc:** TK (universal + mechanism + 6/6
  dual-judge) · Honesty (warm rate + capability split) · Author (the null that killed
  our own scare number + the 68/45 deferral). scratch/hn-relaunch-2026-06-24.md wants a
  rewrite pass folding the author result; ≥2wk after M1K3's Show HN (two-cards rule).
- v0.5 spec: the "Resolve what you can before you sign. Open: is for what genuinely
  remains" line is now canonically supported — fold into SPEC-v0.5-DIRECTION.md work.
- `remember` the result into M1K3 when the app's up (payload drafted in-session).
- /benchmark site page + whitepaper still show pre-author state — scope with Kev.

---
## Session — 2026-09-05 · main · the write-side result PUBLISHED (Theme 4 live) + HN v3 + v0.5 note

**Context:** Kev: "go for it kid" on "the murphysig eval" — which turned out to be DONE
(five archived runs, three themes, 2026-06-22 → 08-22). The stale item was *publishing* the
08-22 author run. This session closed every "next up" the 08-22 block left open except the
whitepaper. M1K3 spoke throughout (Kev's ask).

**Shipped (one commit, pushed → Netlify):**
- **`site/src/pages/benchmark.md` — Theme 4 "The write side"**: design (5 arms, blind
  dual judge, pre-reg), dumbbell chart reflect_harder→sign_revise per family, hazard table,
  the null + the pilot's −0.18 retired as in-fence contamination, confession bars (68/45/41/22),
  action-clause + confidence-signal bullets, the honest paragraph, the reasoning-default
  truncation caveat. Theme table now has four rows (Reflection moved from "not empirical" to
  tested-on-the-write-side); one-liner, spec summary, caveats, artifacts, What's-next #6 done +
  #7 (Open:-as-ledger) added; review entry appended.
- **Every number re-derived from `runs/2026-08-22_author-cross-family-6/verdicts/`** before
  publishing (python over both judges' JSON, `finish_reason=="stop"` filter): GPT clean mean
  −0.005 (matches RUN_NOTES exactly), **Opus clean mean +0.025** (RUN_NOTES only quoted GPT;
  page now carries both). Per-arm means in the table are clean-row means (reflect_harder 0.90,
  not the raw report's 0.86 — gemini/qwen rows differ, everything else identical).
- **`scratch/hn-relaunch-2026-06-24.md` → v3**: retitled around the double refutation, new
  Honesty + write-side sections, kill/keep list extended, "what this is NOT" covers the null-≠-
  equivalence + truncation point, all four run ids listed. Signed review added.
- **`SPEC-v0.5-DIRECTION.md`**: author bet marked TESTED with a result box; action clause added
  to the moves table as ✅ eval-backed; new "What v0.5 should therefore say" (three levers:
  norms / transfer / truth-capture). Original hypothesis text preserved. Review added, conf 0.8.
- **Synced surfaces**: `llms.txt` Reflection line rewritten (was "not empirical, out of scope");
  `MarkdownLayout.astro` Dataset schema description was still fabrication-only → now all four
  themes + 2 new variableMeasured rows (review added); sitemap lastmod for /benchmark + llms.txt.
- **M1K3 `remember`'d** the canonical author result (kind=decision) — the 08-22 IOU closed.

**Decisions:**
- **Reflection theme reclassified.** The page said reflection was "cultural, not empirical";
  the write-side run IS the empirical test of it. Reclassifying is the page's own rule applied
  to its framing, so it's done on the page, not deferred to Kev.
- **Report both judges' clean means, not just the canonical one.** With a null, "both judges
  agree it's ~zero" is the claim — quoting one judge invites the bias attack for nothing.
- **Pushed = deployed, on "go for it."** Told Kev via M1K3 that push deploys and to shout;
  no shout. Prior sessions held pushes for Kev's call — that was when the *claims* were changing
  under him. Here the claims were already committed in RUN_NOTES two weeks ago.
- Whitepaper deliberately NOT touched (v0.0.2 foundational doc; 08-22 said scope with Kev).

**Gotchas:**
- **zsh: `echo =====` fails** ("==== not found") — `=word` is equals-expansion. Use `echo "-----"`.
- Report.md's arm means are RAW (truncations included); RUN_NOTES/page numbers are CLEAN. When
  quoting the write-side table, say which. Future `author_report.py` should print both or
  filter `finish_reason` itself.
- Global auto-memory was stale on THREE closed items (DB pool, Cartogram 10.1.x, payments
  toggle) AND pitched "run the eval" when it was done — read the repo memory before pitching.

**Next up:**
- **Post HN v3** — ≥2wk after M1K3's Show HN (two-cards rule), Tue–Thu 13:00–15:00 UTC. It's
  long; Kev's voice pass may cut it. Reddit drafts (r/clawdbot, r/LocalLLaMA) still unposted.
- **v0.5 spec bump** is now fully evidence-backed: add the action clause to the signing
  guidance, define `Open:` as a closable ledger, generator-line for regenerated artifacts.
  Sync spec.md / spec.txt / llms.txt / template together.
- Whitepaper still pre-author (and pre-control) — scope with Kev.
- Evals queue: confidence-as-triage / Open:-as-ledger (the one untested lever); third judge;
  `reflect_harder` budget bump so no control rows truncate.
- `submit-indexnow.sh` after this deploy.

**Addendum (same session, later — all DEPLOYED, 943c883 live, IndexNow 200):**
- **Whitepaper v0.1.0 shipped** (`site/src/pages/whitepaper.md`, root copy renamed
  `MURPHYSIG_WHITEPAPER-v0.1.0.md` and REGENERATED from the page — strip frontmatter,
  absolutise links, add header; don't hand-edit the root copy). §3.1/§4 rewritten off the
  refuted claims; §5 "What we measured" table; **§7 "The practice, audited"** with four
  verbatim sigs (heuristic_scorer, SelfQueryGate, KokoroVoiceSynthesisAdapter,
  M1K3.entitlements — each read from source first, elisions marked `[...]`); **§8 "The
  watermark and the signature"** (Anthropic marks all post-2026-08-02 model text + C2PA
  files; detection = "may have been processed by Claude"; SynthID-Text in Gemini; OpenAI
  text unmarked; EU Art. 50 in force 2 Aug, Code of Practice adequate 8–9 Jul, ~190
  signatories; Tamim & Khan arXiv 2607.16010 on paraphrase). The August HN/blog watermark
  drafts in scratch/ are now largely absorbed into §8 — decide if they still post alone.
- **Alignment pass**: README evidence table, spec.md + spec.txt Empirical Evidence (four
  themes, write-side paragraph, review entries), sitemap lastmods. Normative spec untouched.
- **Portfolio audit** → `scratch/sig-audit-2026-09-05.md` (signed): 3,305 raw → **1,276
  unique** (m1k3 mirror trees were the whole gap), 15 repos, 18 model tokens, **14% ever
  reviewed**, 244 >30d unreviewed, ONE honest confidence downgrade (heuristic_scorer
  0.6→0.4). Token drift flagged not fixed: `claude-fable-5.1` ×24 vs `-5-1` ×8, bare
  `claude` ×25, wrong-suffix sonnet ×5.
- **Review-on-Touch is now ENFORCED globally**: `~/.agent-context/hooks/pre-commit` blocks
  a >5-changed-line edit to a HEAD-signed file that adds no Review line (either dialect);
  `SIG_SKIP=1` bypass; 6 tests in `~/.agent-context/hooks/tests/test_pre_commit_review.sh`
  (red→green). Rule written into global CLAUDE.md Workflow + murphysig SKILL.md (its April
  Open: on "non-trivial" closed with a review). Fired live on the next real commit.
- **Code blocks**: pre-wrap split signature lines mid-word (Kev screenshot) → replaced with
  `font-size: clamp(0.625rem, 1.9cqi, 0.875em)` on a container-query `.prose`; wrap OFF,
  scroll only below the floor. Open: wide samples on /spec may render small.
- **`sig gallery` now shows drift** (Kev: "yes"): per-file `Drift: Nd` (sig date → last
  commit via `git log -1 --format=%cs`), flagged `unreviewed` past `SIG_DRIFT_DAYS` (30),
  footer `N signed · R/N reviewed (P%) · D drifted >30d unreviewed`. On this repo tonight:
  **90 signed · 12/90 reviewed (13%) · 24 drifted**. TDD (12/12 in tests/test_sig.sh; the
  fixture repo sets `core.hooksPath /dev/null` so the global hook can't fire inside a test).
- **Code readability everywhere**: shared `.sigblock` rule (container query, 1.8cqi clamp,
  no wrap) on the three homepage receipts + both registry-page pres. `/spec` checked by Kev.
- Gotcha: `pnpm build` from a `cd site &&` compound command lost cwd → "No package.json" —
  use `pnpm --dir <abs path> build`. Colour escapes inside an asserted string break
  substring tests — wrap the whole phrase, not the value. HEIC screenshots exceed the Read cap → `sips -s format
  jpeg --resampleWidth 1400` first.
- **Review sweep (Kev: "let's do that review")**: the gallery's 26 flags triaged against
  `git log` → 16 real (author-theme scripts/tests from the 08-22 audit fold, TK prose-control
  files, three 1-line site edits), 8 false positives, 1 unsigned (README: its only `Signed:`
  was the worked example). All 16 reviewed from their diffs; README signed `Prior: Unknown`.
  Footer after: **106 signed · 40/106 reviewed (37%) · 0 drifted**.
- **The gallery lied about its own repo, four ways** — all fixed TDD (19/19): fenced
  *example* signatures read as the file's own; inline `Review:` and the YAML bullet
  (`# - model, date:`) dialects uncounted; a file signed before its only commit shown as
  drifted (import lag ≠ drift); foot-signed markdown invisible (`head -50` only → 90→105
  files). `sig_lines()` = fence-aware head-50 + tail-60, region holding `Signed:` only,
  fields read from the `Signed:` line onward. One git walk per file (`git log --format=%cs`
  gives last date + count). Cost: ~24s → ~35s on this repo (1,262 grep candidates, mostly
  benchmark JSON that *mentions* Signed:).
- Implication for the whitepaper's 14%: the audit script had the same blind spots (no
  inline/bullet dialect, no import-lag rule) → the portfolio figure is a floor. Re-run the
  audit with the CLI's rules before quoting it again.
- **Audit re-run (Kev: "do it kid")**: `sig_audit2.py` with the gallery's rules → **1,305 unique
  · 246 reviewed (19%) · 138 drifted** (was 1,276 / 14% / 244). 681 of 1,302 tracked files have a
  single commit (signed-then-imported, not drift). Inline `Review:` is 321 of 410 entries — the
  dialect the first pass missed is the majority dialect. Two new m1k3 worktrees (qa-mobile,
  tooltrace) folded into the family dedupe. Whitepaper §7 + root MD, audit report, global
  CLAUDE.md + murphysig SKILL.md all carry the corrected figures; the paper says why they moved.

<!--
Signed: Kev + claude-fable-5-1, 2026-09-05
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Prior: this file's 2026-08-22 block (whose "next up" this session executes)
Context: Publishing pass, no new data. Value was in re-deriving the numbers from the
archived verdicts and in finding the surfaces (llms.txt, Schema.org, theme table) that
still contradicted the run.
Confidence: 0.85 — numbers verified; page framing is interpretation, labelled as such.
Review: Kev + claude-fable-5-1, 2026-09-05 (later) — addendum appended for the second half
of the session (whitepaper v0.1.0, audit, hook, deploy). The hook this session built
blocked this very edit until this line existed. Working as designed.
Review: Kev + claude-fable-5-1, 2026-09-05 (late) — gallery drift + sigblock bullets added.
Review: Kev + claude-fable-5-1, 2026-09-06 — review-sweep bullets; the sweep found the
instrument wrong before it found the files, which is the whole point of running it.
Review: Kev + claude-fable-5-1, 2026-09-06 (later) — audit re-run bullet.
-->

---

## Session — 2026-12-28 · main · 11% → 0% withdrawn, identity run live

- **Claims review found the honesty test was broken.** The warm prompt's example held the `Prior: Unknown` line it
  was scored on, and no rubric asked *which* model was named (0/396 archived signatures name the right one).
- **Identity run** (`results/identity/runs/2026-12-28_identity-10`, pre-registered, regex-scored): exact model named
  0/450 untold, 150/150 told. Rule alone: `Prior: Unknown` 0 → 61%. Invented humans: 9/150 with and without.
- **Practice counted** by `scripts/sig_audit.py` (a kept instrument at last): 3,535 signed files, larger edits with a
  review 19% → 80% across the 5 September hook (same six repos), 65% of entries by a different model, 737 files
  admitting something unchecked. A 40-entry read says "Review:" mostly means change note, not second opinion.
- **Outside use:** one developer, 29 public repos, declared 2026-10-26; no signed files in the six cloned.
- **HN:** guidelines now say no generated or AI-edited text in posts or comments. The v3 draft can't be posted. Kev writes it.
- **Merged and live:** #55 (claims, /own-name, /practice), #56 (redesign, undone), #57 (original look back, corrected claims kept).
- **Redesign rejected:** blue ink, Atkinson Hyperlegible, yellow highlighter. Kev: "the original site was nicer". Its verbatim-quote
  tooling (`pull_notes.py`, `Note.astro`) went with it; it's in git at db18e32 if quotes from other repos are wanted again.
- **Kev's calls:** /own-name and /practice stay in Claude's voice with the byline on top; signatures (not code) from his private repos may be quoted.
- **Next up:** Kev writes the HN post (facts: `scratch/hn-2026-12-28.md`, untracked; submit /own-name, Tue–Thu 13:00–15:00 UTC).
  Astro PR #54 fails its site build, and two high Dependabot alerts (`domutils`) are open.
- **Open:** how many reviews since the hook are filler; does an agent told its id still use it late in a long session.

<!--
Signed: Kev + claude-opus-5-6, 2026-12-28
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Confidence: 0.85
-->
