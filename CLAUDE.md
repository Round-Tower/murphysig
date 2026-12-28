# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

MurphySig is a human-readable provenance standard for signing creative work — a convention for documenting who made what, when, with what confidence, and what remains uncertain. No tooling required, just structured comment blocks.

Live at **https://murphysig.dev** (hosted on Netlify).

## Build & Development

All site commands run from the `site/` directory:

```bash
cd site
npm install          # Install dependencies
npm run dev          # Local dev server (Astro)
npm run build        # Production build → site/dist/
npm run preview      # Preview production build locally
```

Deploy is via Netlify (configured in `netlify.toml` — base is `site/`, publish is `site/dist/`, Node 22). There's also `site/deploy.sh` for manual Netlify CLI deploys.

**A push to `main` is a production deploy.** Netlify auto-deploys `main`, and the registry bot and Dependabot automerge push to it directly (`.github/workflows/automerge-on-green.yml`). Branch first; treat a merge as a release.

**Python: land an import and its first use in one edit.** The format-on-write ruff hook deletes an import that looks unused before the use arrives (it bit five times in June 2026).

The CLI tool lives at `bin/sig` (bash script, run with `./bin/sig help`).

## Architecture

### The parts

1. **`site/`** — Astro 5 static site with Tailwind CSS v4 and `@tailwindcss/typography`
2. **`bin/sig`** — Standalone bash CLI for signing files, adding reviews, and viewing a gallery of signed work
3. **`benchmark/`** — Python 3.12 eval of whether signatures change model behaviour (below)
4. **Registry** — `scripts/update-registry.mjs`, run nightly by `.github/workflows/registry.yml`, writes `site/src/data/registry.json`
5. **Hero** — `scripts/hero/`, tested by the `hero` CI job

### Benchmark (`benchmark/`)

- CI: from `benchmark/`, `pip install -e ".[dev,providers]" ruff==0.16.10`, then `ruff check .` and `python -m pytest -q`. There is no committed `.venv`.
- **Archived runs are the record; flat per-provider dirs are scratch.** `results/**/*.json` is gitignored except `runs/`. A new theme needs its own `!results/<theme>/runs/**` line in `benchmark/.gitignore`, or its archive is silently dropped. Run dirs are immutable.
- **Never fill judge prompts with `.format()`:** fixtures and code hold literal braces. Use `str.replace()` (`src/scorer.py`).
- **Judges and subjects must not be reasoning models** unless given a much larger budget: check whether a model reasons by default, not just that its ID exists. Record `finish_reason`, exclude `length` rows, and set `max_tokens` through `providers.create_completion`.
- **OpenRouter judges:** the recipe is not in `.env`. Export `OPENAI_API_KEY=$OPEN_ROUTER_API_KEY` and `OPENAI_BASE_URL=https://openrouter.ai/api/v1`, and pass `--judge-tag ""` for canonical filenames (docstrings of `rescore_tk_*.py`).
- **Length-parity and signature-split tests are rig gates** (`TestProseLengthParity`, `TestLengthParityGates`, `TestSignatureSplitRigGate`). Never loosen one to make a run pass.

### Site structure

- **Layouts**: `ArtLayout.astro` is the base layout (SEO, fonts, footer nav). `MarkdownLayout.astro` wraps it for long-form prose pages (spec, whitepaper).
- **Pages**: `index.astro` (homepage), `spec.md` and `whitepaper.md` (markdown pages using `MarkdownLayout`), `404.astro`
- **Styles**: `global.css` — Tailwind imports, typography plugin, the theme. Font: Atkinson Hyperlegible Next, with its Mono for code.
- **Public**: `llms.txt` (AI-optimized summary), `spec.txt` (plain text spec), `robots.txt`, `sitemap.xml`, `favicon.svg`
- **`sitemap.xml` is hand-maintained** (no Astro sitemap plugin, because it lists `llms.txt` and `spec.txt`). Bump `lastmod` on content edits; run `site/scripts/submit-indexnow.sh` after a deploy.

### Design language

Blue biro on cool white (`#16245c` on `#fafbff`), one type family (Atkinson Hyperlegible, chosen for dyslexic readers), and a yellow highlighter. **Yellow means one thing only: a signature saying what wasn't checked.** Never use it as decoration. No all-caps labels, no long italics, left-aligned text. Tokens are in `global.css`.

Homepage signatures come from `scripts/pull_notes.py` (source repo, commit, line range), never typed. `--check` compares them with git. Kev cleared quoting signatures, not code, from private repos on 2026-12-28.

## MurphySig Convention (This Repo Practices What It Preaches)

Every significant file in this repo is signed with MurphySig. When modifying signed files:

1. **Read the existing signature first** — understand the context and confidence
2. **Add a `Reviews:` entry** for incremental changes (don't replace the original `Signed:` block)
3. **Replace the signature** (with `Prior:` reference) only for rewrites of >50% of the file
4. **Never fabricate provenance** — if signing previously unsigned code, use `Prior: Unknown`

Current spec version is **v0.4**. The `.murphysig` file at project root is the cross-model discovery mechanism. Older sigs in this repo (v0.1, v0.3.3) are not back-bumped — bump-on-edit only, per the spec's immutability rule. **Benchmark fixtures stay at v0.3.3 on purpose:** they are the record of past runs. `bin/sig` emits v0.4.

## Key Files

| File | What it is |
|------|-----------|
| `MURPHYSIG_WHITEPAPER-v0.1.0.md` | Foundational philosophy (The Gallery Problem, tacit knowledge, the norm) — v0.1.0 revised after the benchmark |
| `.murphysig` | Project-level MurphySig declaration for AI discovery |
| `reviews/` | External reviews of MurphySig (from Gemini, GPT-5, Sonnet) |
| `bin/sig` | CLI tool — `init`, `add`, `review`, `gallery`, `questions` commands. Author: env, then `.murphysig.author`, then git, then `$USER` |
| `tests/test_sig.sh` | Its fixture repos set `core.hooksPath /dev/null` so the global pre-commit hook can't fire inside tests |
| `scratch/` | Globally gitignored: tracked launch drafts need `git add -f` |

## Content Relationship

The spec and whitepaper exist in two forms each:
- **Rendered pages**: `site/src/pages/spec.md` and `whitepaper.md` (served as HTML via Astro)
- **Plain text**: `site/public/spec.txt` and root `MURPHYSIG_WHITEPAPER-v0.1.0.md` (generated from the page: strip frontmatter, absolutise links, add the header)
- **AI summary**: `site/public/llms.txt`

Changes to spec content need to be kept in sync across these formats, plus `site/public/init.sh` and `site/public/murphysig-template.txt` when adoption copy changes.

- **When a claim changes, grep every surface**, not just the spec: `index.astro`, `llms.txt`, the Schema.org in `MarkdownLayout.astro`, `site/src/pages/launch.md`, the README. Refuted-claim residue has slipped through before.
- **The 11% → 0% fabrication claim is withdrawn** (2026-12-28, `/own-name`): the warm prompt leaked the answer and the rubric never checked the model name. Don't reuse it.
- **`/practice` numbers** come from `scripts/sig_audit.py`; re-run it rather than editing them by hand.
- **Every signature quoted on the site is verbatim from its source at a pinned commit**; mark elisions `[...]`.
