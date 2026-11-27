#!/usr/bin/env bash
# Scaffold: a Hard Hat project in the middle of the UI phase (stage 5).
set -euo pipefail
mkdir -p docs/project
cat > CLAUDE.md <<'MD'
skill: design-project-coordinator 0.14.0

# Przepiśnik (iOS)

Mode: single session (Claude Code).

## Working with the person
The person is a product designer. Polish. Do not explain design terms.
MD
cat > docs/project/STATE.md <<'MD'
# Stan

## Koordynator
Etap 5: kierunek wizualny. Bramka UX zamknięta 2026-11-18.
Następny krok: trzy kierunki wizualne na stronie UI w Figmie.

## design-ui
w toku: inwentarz kategorii (etap 5c)
MD
cat > docs/project/PLAN.md <<'MD'
# Plan

- [x] 0 Setup i plan
- [x] 1 Problem i użytkownicy
- [x] 2 Architektura informacji
- [x] 3 Przepływy
- [x] 4 Ekrany i stany (Bramka UX)
- [ ] 5 Kierunek wizualny
- [ ] 6 Tokeny i komponenty
- [ ] 7 Ekrany hi-fi (Bramka „gotowe do kodu”)

| Ekran | JTBD | Status |
| --- | --- | --- |
| Lista przepisów | Znaleźć przepis na dziś | gotowe (UX) |
| Przepis | Ugotować krok po kroku | do sprawdzenia |
MD
cat > docs/project/DECISIONS.md <<'MD'
# Decyzje

- 2026-11-12: Platforma iOS, SwiftUI.
- 2026-11-15: Nawigacja: tab bar z trzema sekcjami.
- 2026-11-18: Bramka UX zamknięta. Audyt: 0 błędów, 1 do rozważenia.
MD
