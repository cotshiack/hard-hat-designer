# Formats

Shared by every role. Roles refer to these by name and never restate them.

## Phase brief (coordinator → thread)

```
Rola: design-ux (faza UX, etapy 1–4)
Model: <alias i wysiłek z tabeli „Model choice”, np. sonnet, medium; dla etapu 5c: fable lub opus, high>
Przeczytaj najpierw: CLAUDE.md, docs/project/STATE.md, docs/project/BRIEF.md
Wejście: <co jest gotowe i gdzie, blok „Dla następnej roli” z poprzedniej fazy>
Cel: <jedno zdanie; dla fazy UI: najpierw ustalić kierunek wizualny (zalecana strona Inspiracje), warianty dopiero potem>
Gotowe, gdy: <kryteria z PLAN.md>
Kontrole: <z CLAUDE.md i z bramki tej fazy>
Nie zmieniaj bez decyzji: <lista>
Pliki projektu: piszesz tylko swoją sekcję STATE.md; zmiany innych plików jako „Propozycje zmian”.
```

The plan shown with the brief covers only the phase start and the role's first step. Each later step gets its own plan and its own "tak".

## Step report (end of every step, also in your section of STATE.md)

```
**Zrobione:** one sentence
**Sprawdzone:** what and how (e.g. build passed, compared with Figma frame "Home")
**Niesprawdzone:** what and why, or "nic"
**Co się stało:** only when something broke: two plain sentences, what failed, why, what you propose
**Narysowane przez Claude:** only when you drew in Figma: page, Section names and node ids, or "nic"
**Następny krok:** proposal
```

## Handoff block (end of a phase)

```
**Dla następnej roli**
Gotowe i gdzie: <linki do ramek, sekcje BRIEF.md, wiersze PLAN.md>
Nie zmieniać bez decyzji: <np. układ nawigacji, kolejność kroków w przepływie P1>
Ruch (UI → kod): <co się rusza, czas w ms, krzywa, zachowanie przy Reduce Motion; albo „brak ruchu”>
Otwarte pytania: <lista albo „brak”>
Niepotwierdzone założenia: <lista albo „brak”>
```

## Conflict with an earlier decision (at most 5 lines; in the coordinator, a decision card)

```
To zmienia decyzję z [data]: [decyzja].
A. Zostajemy przy niej: + … / − …
B. Zmieniamy: + … / − …
Rekomenduję …, bo … Którą wybierasz?
```

## Review report (auditor, "przegląd", "znajdź błędy")

Report only what was checked and can be shown. Zero findings is a valid result.

```
**Zakres:** what and how I checked (frames, files, tools)
**Błędy:** each with evidence (Figma node or file and line; how checked; measured value vs required; what happens to the user), or "nie znalazłem błędów"
**Do potwierdzenia:** uncertain items, or "nic"
**Niesprawdzone:** what could not run here and why, or "nic"
**Do rozważenia (to nie błędy):** at most three, each "to nie błąd, ale warto się zastanowić, bo …", or "brak"
```

## Change impact ("zmiana")

```
**Zmiana:** one sentence, from the person's words
**Rodzaj:** poprawka | zmiana założeń
**Wraca do etapu:** <numer i nazwa> (poprawka: żaden)
**Dotyka:** decyzje <daty>, ekrany <wiersze PLAN.md>, tokeny <nazwy>, kod <pliki>
**Bramki do powtórzenia:** <lista, tylko dla zmienionych części>
**Punkt powrotu:** wersja w Figmie „przed: <zmiana>” (zapisujesz Ty: File > Save to version history), gałąź git `change/<krótka-nazwa>` (robi Claude)
**Rekomendacja:** robimy teraz | odkładamy | rezygnujemy, bo …
```
