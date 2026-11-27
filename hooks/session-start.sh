#!/usr/bin/env bash
# Hard Hat SessionStart hook: prints only the note that fits this project.
# Reads nothing but the project's CLAUDE.md; writes nothing.
dir="${CLAUDE_PROJECT_DIR:-$PWD}"
file="$dir/CLAUDE.md"

if [ ! -f "$file" ]; then
  cat <<'NOTE'
Hard Hat plugin is installed and this project has no CLAUDE.md. If the person describes a new app, website or product to build, plan or design, call the `hard-hat:design-project-coordinator` skill first and write nothing before it: its reply opens with the "Używam Hard Hat…" line, once, and runs the setup before any technology choice, plan, data model, screens or code. If the message says "bez procesu" or "szybki szkic", do the work without setup, labelled "Szkic roboczy (poza procesem)", and end with one sentence: "Jeśli to ma być nowy produkt, napisz „uruchom setup”." Hard Hat never acts on its own: it proposes a plan and waits for "tak" before creating or changing anything. For any other work, ignore this note.
NOTE
elif grep -q "design-project-coordinator" "$file" 2>/dev/null; then
  cat <<'NOTE'
This is a Hard Hat design project. Before the first task, read CLAUDE.md and docs/project/STATE.md and follow them. A phase (UX, UI, code) starts through the `hard-hat:design-project-coordinator` skill: brief, model, then the role. Nothing is created or changed without a plan the person accepted with "tak".
NOTE
else
  cat <<'NOTE'
Hard Hat plugin is installed, but this project has its own CLAUDE.md: work by that file. Use Hard Hat only when the person names it or says "uruchom setup".
NOTE
fi
exit 0
