# Hard Hat

A Claude plugin that guides a product designer and Claude through the full design process, from project setup to handoff. Work in progress.

## Status

| Part | Type | Version | State |
| --- | --- | --- | --- |
| `design-project-coordinator` | skill | 0.18.0 | Draft: plan first then act, Figma setup in a team project (not Drafts) after checking plan and seat, every phase starts through the coordinator, one announcement, Claude's frames listed for the audit, stage 7b placed after hi-fi, announce line in the person's language, compact rules in CLAUDE.md, motion line in the handoff, Cowork mode and a clear answer for chat without a folder, drawing default set once in setup, optional stage 7b (test with people), narrower trigger, "bez procesu" escape, respects an existing CLAUDE.md, two working modes, model choice per task, procedures (zmiana, dodaj ekran, cofnij) in `references/`, how much to explain asked in setup, colleague tone, stage map, gates recorded in DECISIONS.md, zmiana and cofnij, existing-product path |
| `design-ux` | skill | 0.7.2 | Draft: UX phase with a draft-first start, follows the drawing default, stage 7b prototype and test script, IA, flows, wireframes, checking the designer's frames |
| `design-ui` | skill | 0.7.0 | Draft: Inspiracje page with sections recommended for the visual direction, plan before every change, follows the drawing default, creative method in `references/` (mode, quality bar, inventory and the rut, idea sentence, plan before drawing, three variants with a dealt bold one, dated tells list, measured Figma scan, steering words), kit and technology as one decision |
| `design-build` | skill | 0.3.3 | Draft: motion from the handoff, SwiftUI or HTML/CSS, tokens first, verified against Figma |
| `design-copy` | skill | 0.2.1 | Draft: interface text support role (voice, glossary, state copy, strings, plurals, accessibility labels), dated list of copy that reads as generated |
| `design-audit` | skill | 0.5.0 | Draft: rule 15 on Claude's listed frames, unknown authorship asked, version check, the review method, own copy of the tells list, Figma order checked only for Claude's frames, one source for both auditor forms, copy checks |
| `design-auditor` | subagent | 0.2.4 | Draft: runs design-audit in Claude Code on `sonnet`, medium effort, Figma write tools blocked |
| `design-status` | subagent | 0.1.2 | Draft: answers "stan projektu" in Claude Code and Cowork on `haiku`, read only, flags an outdated CLAUDE.md |
| `hooks` | hook | 0.3.0 | Draft: SessionStart script that prints only the note for this project (no CLAUDE.md, Hard Hat project, other CLAUDE.md) |

## Install

Checked 2026-11-26 against Anthropic's help pages ([Use plugins in Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude), [one Plugins page](https://support.claude.com/en/articles/17740565-manage-plugins-skills-and-connectors-from-one-plugins-page), [Publish a plugin](https://code.claude.com/docs/en/plugins/publish.md)). The sidebar menu is being renamed from **Customize** to **Plugins**; the steps are the same under either name.

**Before you start (from 2026-11-30):** plugins need **Skills** (renamed **Plugins**) and **Code execution and file creation** turned on in settings, or they stop working in the desktop app, Cowork and the Code tab.

**Option A – from GitHub (recommended, gets updates):**

1. Open **Plugins** (or **Customize > Plugins**) in the sidebar.
2. Click **Add** > **Add marketplace** > **Add from a repository** and enter `cotshiack/hard-hat-designer`.
3. Install `hard-hat` from that marketplace. Later versions arrive with **Update** on the marketplace.

A private repository needs access for Claude's GitHub app; the help pages do not describe that step, so connect GitHub when the dialog asks.

**Option B – upload a file:** on the Plugins page choose the upload option and pick `hard-hat-<version>.zip` (built by `scripts/package.sh`, `.claude-plugin/` at the zip root). Upload a newer zip to update.

**Claude Code:** `/plugin marketplace add cotshiack/hard-hat-designer`, then `/plugin install hard-hat@hard-hat-designer`. Plugins installed in the Claude app also sync to Claude Code (v2.1.273 or later).

**Verify:** type `/` in a chat and look for `hard-hat:design-project-coordinator`, then write `pomoc`.

### What works where

| Part | Claude Code | Cowork | Chat |
| --- | --- | --- | --- |
| Skills (all six) | yes | yes | yes |
| Hook (SessionStart) | yes | yes | no, shown greyed out |
| Subagents `design-auditor`, `design-status` | yes | yes | no; the coordinator runs the review as a separate conversation |
| Project files (`CLAUDE.md`, `docs/project/`) | the repo or folder | the connected folder | no fixed place; Hard Hat asks you to move to Claude Code or Cowork |

## Changes

See [CHANGELOG.md](CHANGELOG.md).

## Plan

The architecture plan (in Polish) is a Claude Doc: https://claude.ai/artifact/A11p213DvMNojjbPy8Sd1g

## Layout

- `.claude-plugin/plugin.json` – plugin manifest
- `skills/<name>/SKILL.md` – one folder per skill
- `hooks/` – SessionStart script (`session-start.sh`) that prints the note for this project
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
