# Hard Hat

A Claude plugin that guides a product designer and Claude through the full design process, from project setup to handoff. Work in progress.

## Status

| Part | Type | Version | State |
| --- | --- | --- | --- |
| `design-project-coordinator` | skill | 0.14.1 | Draft: two working modes, model choice per task, procedures (zmiana, dodaj ekran, cofnij) in `references/`, how much to explain asked in setup, colleague tone, stage map, gates recorded in DECISIONS.md, zmiana and cofnij, existing-product path |
| `design-ux` | skill | 0.6.0 | Draft: UX phase with a draft-first start, IA, flows, wireframes, checking the designer's frames |
| `design-ui` | skill | 0.6.0 | Draft: creative method in `references/` (mode, quality bar, inventory and the rut, idea sentence, plan before drawing, three variants with a dealt bold one, dated tells list, measured Figma scan, steering words), kit and technology as one decision |
| `design-build` | skill | 0.3.0 | Draft: SwiftUI or HTML/CSS, tokens first, verified against Figma |
| `design-copy` | skill | 0.2.0 | Draft: interface text support role (voice, glossary, state copy, strings, plurals, accessibility labels), dated list of copy that reads as generated |
| `design-audit` | skill | 0.3.1 | Draft: the review method, one source for both auditor forms, copy checks |
| `design-auditor` | subagent | 0.2.2 | Draft: runs design-audit in Claude Code on `sonnet`, medium effort, Figma write tools blocked |
| `design-status` | subagent | 0.1.0 | Draft: answers "stan projektu" in Claude Code on `haiku`, read only |
| `hooks` | hook | 0.1.0 | Draft: SessionStart note that points new app, site or product work to the coordinator |

## Install

- claude.ai (chat, Cowork, desktop app): Customize > Plugins > Add > Add marketplace, enter `cotshiack/hard-hat-designer`, then install `hard-hat`. For a private repo, connect GitHub and give the Claude GitHub App access when the dialog asks.
- Or Customize > Plugins > Add > Upload plugin with a .zip of this repository.
- Claude Code: `/plugin marketplace add cotshiack/hard-hat-designer`, then `/plugin install hard-hat@hard-hat-designer`.

## Plan

The architecture plan (in Polish) is a Claude Doc: https://claude.ai/artifact/A11p213DvMNojjbPy8Sd1g

## Layout

- `.claude-plugin/plugin.json` – plugin manifest
- `skills/<name>/SKILL.md` – one folder per skill
- `hooks/` – SessionStart note that points new app, site or product work to the coordinator
- `agents/design-auditor.md` – read-only reviewer subagent
- `agents/design-status.md` – read-only status subagent
- `evals/` – behaviour tests (`claude plugin eval`)
- `scripts/` – consistency check and packaging (not shipped in the zips)

## Development

1. `python3 scripts/check.py` checks versions (plugin.json, README, SKILL.md), skill names and description length, claude.ai-safe frontmatter, agent models and relative links.
2. `scripts/package.sh [dir]` runs the check and builds `hard-hat-<version>.zip` and `zip-<version>/<skill>.zip` from HEAD (default dir: `dist/`).
3. Behaviour tests, from the repo root (about $0.05 per case and run):

   ```
   claude plugin eval . --scaffold --trust-plugin --runs 1 --ablation none \
     --allow-tools "Read(/$PWD/**)" "Grep(/$PWD/**)" "Glob(/$PWD/**)"
   ```

   `--allow-tools` lets the skills read their own `references/` (the eval sandbox blocks paths outside its workspace otherwise). `--scaffold` runs the cases' own `fixture.sh`, which only writes a sample project into the temporary workspace. `--case <name>` or `--tag <tag>` runs a subset. Cases tagged `known-gap` describe behaviour the plugin does not have yet.
