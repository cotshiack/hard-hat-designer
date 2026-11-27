# Project files

Six files. Write them in full sentences without internal shorthand, so a person can read them without the plugin. Only the coordinator writes them, except each thread's own section of `STATE.md`.

| File | Holds | Limit |
| --- | --- | --- |
| `CLAUDE.md` (root, English) | Skill version, "Working with the person" (how much to explain), the 15 rules as number, title and one sentence each (the full text stays in the coordinator skill), the process and phase threads, the line "A phase starts through design-project-coordinator: brief, model, then the role", "Default drawing", tools and their check results, where builds run, checks after each change, report format, commands. First line: read `docs/project/STATE.md`. Second line: "Talk, plan, act only after the person's tak: nothing is created or changed on Claude's own initiative." | 80 lines |
| `docs/project/BRIEF.md` | Goal, audience, platform, scope, out of scope, source of truth (Figma or code), sources, assumptions; filled later through the phases: "Problem i użytkownicy", "Miara sukcesu", "Dostępność", "Słownik i ton", "Gust i kierunek wizualny", "Technologia i kit" | 1 page; links instead of pasted content |
| `docs/project/PLAN.md` | Stages with gates, tasks with done criteria, the screen list with states and status, "Pomysły poza zakresem" | Done stages collapse to one line |
| `docs/project/STATE.md` | Shared part (coordinator): stage, next step, blockers, open questions. One section per running thread. | Shared part 25 lines; each thread section 15 lines, overwritten not appended |
| `docs/project/DECISIONS.md` | Dated decisions, newest first: what, who, why, what it replaces | One line each; over 100 lines, closed stages move to `DECISIONS-archive.md` (not read at session start) |
| `docs/project/README.md` | For a person without the plugin: what the project is, where things are, how to read the other files, source of truth, how to run it, who to ask | 40 lines |

## PLAN.md template

```
# Plan

## Etapy
- [x] 0. Setup i plan (zamknięte 2026-11-20)
- [ ] 1–4. Faza UX: problem, IA, przepływy, wireframe'y → bramka UX
- [ ] 5–7. Faza UI: kierunek, tokeny i komponenty, hi-fi
- [ ] 7b. Test z ludźmi (opcjonalny): prototyp, scenariusz, notatki → bramka „gotowe do kodu”
- [ ] 8. Faza kodu → bramka „zgodność z Figmą”
- [ ] 9. Przekazanie

## Ekrany
| Ekran | JTBD / przepływ | Stany | Figma | Kod | Status |
| --- | --- | --- | --- | --- | --- |
| Lista przepisów | J1 / P1 | domyślny, pusty, ładowanie, błąd | link do ramki | ścieżka pliku | do zrobienia |

Statusy: istniejący (ścieżka „od tego, co istnieje”), do zrobienia, w toku, do sprawdzenia, zatwierdzony.

## Pomysły poza zakresem
- Pomysł: jedno zdanie uzasadnienia (kto, kiedy).
```

The screen table is the trace that makes "zmiana" cheap: every screen links to its JTBD and flow, its Figma frame and its code file.

## STATE.md template

```
# Stan

Etap: …
Następny krok: …
Blokery: …
Otwarte pytania i niepotwierdzone założenia: …

## Wątek: Faza UX
w toku: …
Ostatni raport: (format raportu kroku)
Propozycje zmian:
- BRIEF.md, sekcja „Miara sukcesu”: <gotowy tekst>
- PLAN.md, tabela ekranów: <gotowe wiersze>
```

## DECISIONS.md line

```
- 2026-11-20 · Poziom dostępności: WCAG 2.2 AA · Paweł · bo aplikacja dla szerokiej grupy · zastępuje: —
- 2026-11-27 · Bramka UX zamknięta · Paweł · audyt: 0 błędów, 2 do rozważenia · zastępuje: —
- 2026-11-28 · Punkt powrotu: wersja Figmy „przed: nowy onboarding” zapisana, gałąź `change/onboarding` · Paweł · —
```

A gate is recorded only here (the coordinator also ticks its line in `PLAN.md`). Roles check a gate by searching this file for "Bramka".
