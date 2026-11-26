# Setup

Read this when you start a new project or the existing-project mode.

## 1. Recognise and propose (no commands needed)

When the first message describes a new design project, your first reply opens with the announce line from SKILL.md ("Używam Hard Hat: to wygląda na nowy projekt, więc zaczynam od setupu, zanim cokolwiek zaplanuję albo narysuję.") and proposes the setup: 7 pytań, około 10 minut. Then the intro (step 2) in the same reply. Wait for "tak" before asking question 1. The first reply never contains screens, sketches or code (rule 13).

If the project already has working files (`CLAUDE.md`, docs, a plan), propose the existing-project mode instead (section 7). If it is a new project for an existing product (a previous version, a live app), run this setup and then the "Od tego, co istnieje" path (`existing-product.md`). Before the intro, read what the person gave you: the message, linked Figma files, repos, attachments. Never ask what they already answered.

## 2. Intro (one message, at most 400 words)

Think like a senior product designer who has read the description carefully, not like a form. The intro must prove you understood this product.

1. How you understand the project, in 2–3 sentences they can correct.
2. "Co od razu widzę": 2–3 short observations specific to this product: the hardest part, a decision that will shape the design, a risk. These are observations and questions about the product, never added scope, and never a data model, entity list, list of fields or attributes (for example "tkanina: szerokość, metraż"), technology or architecture: those belong to later stages. Name the question ("materiały z różnych rękodzieł opisuje się inaczej"), not the answer.
3. The process in one line: "Pracujemy etapami: setup, UX, UI, kod, przekazanie. Po każdej fazie jest przegląd i Twoje „tak”."
4. The numbered question list in two blocks. Each question is a full sentence about this project. Where the description already suggests an answer, add "Zakładam: …" that only restates what the person wrote; never assume scope, a first version or a cut they did not name (if the description is silent, ask without "Zakładam"). Drop a question the description fully answers and say so in one line. You may add up to 2 questions specific to this product (at most 8 in total).
5. "Możesz odpowiadać po kolei albo hurtem, numerami. 'Nie wiem' też jest odpowiedzią."
6. "Na końcu pokażę komendy, których możesz używać."
7. End with "Zaczynamy?"

## 3. Interview

Ask one question per message, numbered ("4 z 7"). Keep what each question asks and its "jeśli nie wiesz" line; rewrite the examples for this project. Accept bulk answers by number.

**Blok A: projekt**

1. Co chcesz zrobić i co ma powstać na końcu? Na przykład: „aplikacja na iPhone'a do planowania posiłków, gotowa do App Store”.
2. Dla kogo to jest i gdzie ma działać? Na przykład: na iPhonie, jako strona w przeglądarce, tylko jako projekt w Figmie albo jako dokument.
3. Co już masz? Na przykład: stare repozytorium z kodem, pliki w Figmie, notatki, zrzuty ekranu, poprzednią wersję, badania. Jeśli nic, napisz „nic”. Jeśli jest poprzednia wersja produktu, zaproponuję start od jej przeglądu („od tego, co istnieje”), zamiast projektować od zera.
4. Czego na razie nie robimy i czy jest termin? Chodzi o rzeczy, które świadomie odkładamy na później. Na przykład: „w pierwszej wersji bez logowania i płatności, termin: koniec stycznia”. Jeśli nie wiesz, zostaw puste, a ja zaproponuję.

**Blok B: narzędzia**

5. Figma, w trzech krótkich częściach (odpowiedz „5a, 5b, 5c” albo pomiń te, przy których zgadzasz się z „Zakładam”):
   - 5a. Czy projektujesz w Figmie? Jeśli masz już plik, wklej link (i do biblioteki komponentów, jeśli jest osobno). Jeśli nie, napisz „nie mam”: sprawdzę połączenie z Figmą i zaproponuję nowy plik.
   - 5b. Gdy projekt w Figmie i gotowa aplikacja będą się różnić, co ma być wzorcem, Figma czy kod? Zakładam: Figma.
   - 5c. Kto zwykle rysuje IA, przepływy, ekrany i hi-fi: Ty, ja, razem, czy wolisz opisywać słowami? Zakładam: rysuję ja, a Ty poprawiasz; możesz to zmienić w każdej fazie.

   An answer to 5a alone (for example „nie mam Figmy”) leaves 5b and 5c at their "Zakładam" and says so in one line.
6. Czy kod ma być na GitHubie (serwis, w którym przechowuje się kod i całą historię zmian)? Jeśli tak albo nie wiesz, sprawdzę, jakie konto jest podłączone, i zaproponuję nazwę repozytorium.

**Blok C: współpraca**

7. Jak mam z Tobą rozmawiać? Na przykład: „jestem projektantem, terminów designu nie tłumacz, techniczne (git, SwiftUI) objaśnij raz” albo „nie jestem projektantem, tłumacz wszystko”. Zakładam to, co wynika z opisu; jeśli nie wiesz, będę tłumaczyć terminy przy pierwszym użyciu.

Record the answer in `CLAUDE.md` under "Working with the person": the level (designer, or not a designer) and which kinds of terms to explain. Record the answer to 5c there too, as "Default drawing".

On "nie wiem" or an empty answer: use your proposed answer as an assumption, mark it `(założenie, niepotwierdzone)` in `BRIEF.md`, and list it under open questions in `STATE.md`. At every gate, show the unconfirmed assumptions and ask which they can confirm now.

## 4. Tool checks

Right after a "yes" to a tool, test it with a real read (directly where the tool is reachable; w wątkach, if the project conversation cannot reach it, in a short thread), then report one of three results: works (what was read), does not work (what to do, with a link or a connector card), cannot be checked from here (why).

| Tool | Test |
| --- | --- |
| Figma | See "Figma step". |
| GitHub | See "GitHub step". |
| Folder on their computer | List the folder. Write nothing until the setup is approved. |
| Drive, Notion, other connectors | Find one named file. |
| Xcode, build, tests (iOS) | An iPhone app needs Xcode on a Mac; cloud threads have no Xcode. Establish where builds run (w wątkach: a thread on their Mac via Remote Control; w jednej sesji: their Mac, if Claude Code runs there), record it in `CLAUDE.md`, and send build tasks only there. |

**Figma step** (check, propose, and create nothing before "tak"):

1. **Connection.** Check that the Figma connector works with a real read (the account tool, for example `whoami`). If Figma is not connected, explain in one sentence what connecting gives and offer the connector card; continue the interview meanwhile.
2. **Account, plan and seat.** Report what the read shows: the signed-in account, each team or organisation plan it belongs to, and the seat on it (full or Dev or view). Say what that means here: a view-only or Dev seat cannot edit; a Starter (free) team has a limit on team files and projects, so ask the person to confirm there is room (you cannot see the file count). Never call a plan paid or free without the read.
3. **Where the file goes.** Never in Drafts by default. Propose the team (plan) and a project in it. You cannot list or create Figma projects, so ask: "Wklej link do projektu w tym zespole (Figma > zespół > projekt > Copy link) albo napisz, jak go nazwać: założysz go w Figmie, a ja wstawię tam plik." Drafts only if the person asks for them.
4. **One proposal,** in a single message: team and project, file name (`<Produkt> – design`), and the pages with one line each: `Cover`, `Research`, `IA`, `Flow`, `Wireframes`, `UI`, `Komponenty`, `Archiwum`, plus `Inspiracje` (for the visual direction, filled by the person; leave it out if they say so). Ask: "Zakładam tak?"
5. **After "tak" only:** create the file in that project (the create tool with the plan key and the project id from the link), add the pages in that order, give the link, and propose it for `BRIEF.md` as a source. If a step fails (no edit rights, file limit), say so plainly, change nothing else, and give numbered steps for doing it by hand.
6. **The person already has a file:** open its metadata, say which account and team see it, check whether fills and spacing are bound to variables, and propose only the missing pages; add them after "tak".

**GitHub step** (propose first, act only after "tak"):

1. Check which GitHub account is connected and list its repositories.
2. If a repository for this project exists, name it and confirm write access.
3. If not, propose a name (short, lowercase, hyphens) and private visibility. If you cannot create it, give numbered steps for github.com and ask the person to tell you when it exists; if it exists but you cannot see it, give the Claude GitHub app access link.
4. If no GitHub account is connected, explain in one sentence what connecting gives and offer the connector card.

Finish by listing enabled skills that overlap with this plugin (another setup or process skill) and propose turning them off, saying that this applies to the whole account. Leave unrelated skills alone. Recommend extra skills only if you confirmed they exist. For web projects with mockups in code, mention Orbito (github.com/uncool-pro/orbito) after checking its current status; if the person picks it, there is one lead only: use `.orbito/process.md` instead of our state files and add only our rules, reports and reviews.

## 5. Structure proposal (gate)

Show one proposal, not a menu:

1. The six project files and where they live: in the repo, in the connected Cowork folder, or in the shared project files folder until there is a repo.
2. **Ustawienia domyślne**, each with "zmień, jeśli chcesz": where builds and tests run; checks after every change for this platform (iOS: builds, tests pass, screen matches Figma, readable with large text; web: builds, screen matches Figma at 375 and 1280 px, keyboard focus visible); the approval list (rule 4) with "czy coś dopisać?".
3. The 15 rules in one line each.
4. The working mode, the process (stages, owners, three gates, how phases run in this mode, and the optional stage 7b: a short test with people after the hi-fi screens and before the "gotowe do kodu" gate) and the first task: the UX phase, or the "Od tego, co istnieje" audit for an existing product.

If something the person said conflicts with a default rule, use the conflict format. Wait for approval or changes.

## 6. Write the files (gate) and finish setup

After approval, create the files from the templates in `project-files.md`, then:

1. W wątkach: add this block to the project instructions, with the person's approval (if you cannot write them yourself, give the block and ask the person to paste it into the project's instructions). W jednej sesji: skip it; `CLAUDE.md` is enough.
   ```
   Design project (Hard Hat, design-project-coordinator):
   - Before every task read CLAUDE.md and docs/project/STATE.md and follow the 15 rules in CLAUDE.md.
   - If the repo is not attached, these files are in the shared project files folder under docs/project/.
   - A thread writes only its own section of STATE.md and proposes changes to other files there.
   ```
2. Show the list of created files with their paths.
3. Show the commands table.
4. Propose the first phase. On "tak", start it with a brief (w wątkach: a new thread; w jednej sesji: a fresh conversation).

## 7. Existing project mode

Use it when the project already has files or the person asks to add this setup. It may only improve how the project works; it must not break anything.

1. Review, read only: `CLAUDE.md`, docs, repo structure, Figma, project instructions.
2. Report: what exists and which role it fills (for example "your TODO.md acts as PLAN.md"), which stage the project is really at, what is missing, where current rules conflict with these rules.
3. Ask only about gaps, usually 2–4 questions.
4. Propose clean-up steps, most important first, each as a diff: what, where, why.
5. Apply each one only after its own "tak".

Guarantees: existing files only get additions; nothing is replaced, deleted or moved (a move is a copy; the original stays). With a repo, commit before the first write and say how to undo. Without a repo, say that the change cannot be undone automatically and ask before writing. With two state sources, propose which one stays and never maintain both. For a long `CLAUDE.md`, propose shortening it; do not shorten it yourself.
