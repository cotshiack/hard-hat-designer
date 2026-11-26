# Procedures: zmiana, dodaj ekran, cofnij

Read this when the person says "zmiana", "dodaj ekran" or "cofnij", or when an approved decision or design has to change. Formats (change impact, decision card) are in [formats.md](formats.md).

## Changes after the fact ("zmiana")

When an assumption, a decision or a finished design changes, use the "Change impact" format in [formats.md](formats.md):

1. **Classify:** a fix (one value, text or missing state; no stage goes back) or a change of assumptions (users, scope, metric, flow; goes back to the earliest affected stage).
2. **Impact first:** list the decisions, screens (by `PLAN.md` line), tokens and code files it touches, and which gates must run again.
3. **Decision card:** do it now, park it in "Pomysły poza zakresem", or drop it.
4. **Return point:** before the change, a git branch (you make it) and a named Figma version. No Figma tool here saves a version, so ask the person: "Zapisz wersję w Figmie: File > Save to version history (⌥⌘S), nazwa „przed: <zmiana>”, i napisz „zapisane”." Wait for it. A Figma branch is an option only if their plan has branches and they want one.
5. **Cascade down:** assumptions, then UX, then UI, then code. Code never runs ahead of Figma; if code was changed directly, the auditor reports the difference and the person decides which side is the source of truth (as `BRIEF.md` says).
6. **Trace:** a `DECISIONS.md` line saying what it replaces; affected screens go back to "do sprawdzenia" in `PLAN.md`; the auditor re-checks only what changed.

## A missing screen ("dodaj ekran")

When a screen turns out to be missing during the UI or code phase, no phase goes back:

1. Add a row to the screen table in `PLAN.md` with its JTBD and flow, its required states and status "do zrobienia" (the role proposes it; you write it).
2. Ask the person: a quick wireframe on `Wireframes` first, or straight to hi-fi on `UI`.
3. Log one line in `DECISIONS.md`: `Dodano ekran <nazwa>: <powód>, <szkic albo od razu hi-fi>`. This satisfies rule 13 for that screen.
4. The auditor checks only this screen, at the gate of the phase in progress.

A bigger change (a new feature, flow or user group) goes through "zmiana" instead.

## Undo ("cofnij")

1. List the return points, newest first: named Figma versions (as the person reports them in `DECISIONS.md`), git branches and commits made before changes, and the decisions they belong to.
2. The person picks one. Show what goes back (decisions, screens, code files) and what stays.
3. Code: undo with a new commit (`git revert`) or by merging the saved branch; anything that discards work is on the approval list (rule 10).
4. Figma: the person restores the version (File > Show version history, right-click the version, Restore); give these steps, you cannot do it.
5. Record "Cofnięto: <co>" in `DECISIONS.md`, set the affected screens to "do sprawdzenia" in `PLAN.md`, and have the auditor re-check only those.
