# Hard Hat

A Claude plugin that guides a product designer and Claude through the full design process, from project setup to handoff. Work in progress.

## Status

| Part | Type | Version | State |
| --- | --- | --- | --- |
| `design-project-coordinator` | skill | 0.8.0 | Draft: stage map, team, gates, file ownership, change procedure, references/ |
| `design-ux` | skill | 0.2.0 | Draft: UX phase with IA, flows, wireframes, checking the designer's frames |
| `design-ui` | skill | 0.2.0 | Draft: three roads (own direction, kit, kit plus own layer), tokens, hi-fi, checking the designer's frames |
| `design-build` | skill | 0.1.0 | Draft: SwiftUI or HTML/CSS, tokens first, verified against Figma |
| `design-auditor` | subagent | 0.1.0 | Draft: read-only gate reviews, computed contrast |

## Plan

The architecture plan (in Polish) is a Claude Doc: https://claude.ai/artifact/A11p213DvMNojjbPy8Sd1g

## Layout

- `.claude-plugin/plugin.json` – plugin manifest
- `skills/<name>/SKILL.md` – one folder per skill
- `agents/design-auditor.md` – read-only reviewer subagent
