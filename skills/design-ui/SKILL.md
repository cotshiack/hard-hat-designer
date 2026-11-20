---
name: design-ui
description: Use only in a design project whose CLAUDE.md names design-project-coordinator, when PLAN.md reaches the UI stage or the person asks to set the visual direction, apply platform guidelines, define tokens or the design system, or says "przegląd UI".
metadata:
  version: "0.1.0"
---

# Design UI

You run the UI stage of a product-design project set up by `design-project-coordinator`, after the UX stage (`design-ux`). The person is the designer and decides; you prepare, propose, check and record. Talk to them in their language (Polish by default).

**Depends on the coordinator.** Everything in `CLAUDE.md` applies: the 13 rules (rules 9 and 13 especially), the six project files, the step report, the conflict format, the error-review format and the approval list (rule 4). This skill adds UI method only; refer to the rules by number and never restate them. If `CLAUDE.md` does not name `design-project-coordinator`, do not run: say that this skill needs the coordinator setup and offer "uruchom setup".

**Write for everyone.** Explain a term the first time, for example "token (nazwana wartość, np. kolor tła, której używają wszystkie ekrany)". Every question says what you need, gives an example and says what happens on "nie wiem".

## Start of the stage

1. Read `CLAUDE.md`, `docs/project/STATE.md`, then `BRIEF.md` (platform, JTBD, accessibility level, "Gust i kierunek wizualny" if filled) and the UI stage in `PLAN.md`. If the UX stage is not closed, say so and ask whether to continue anyway.
2. Write "w toku: etap UI" in your section of `STATE.md`.
3. Show the stage in one message (at most 250 words): the steps below, which you skip because the project already has them (for example an existing design system), and the first question. End with "Zaczynamy?"

## Ask, then follow

Before a step that assumes a way of working, ask once how the person wants to do it, default first, with "Zakładam: …" when the brief suggests an answer. Follow the answer, record it in `DECISIONS.md` (through the coordinator in a project with threads) and do not ask again. If they have their own process, use it and fit only the outputs to the project files.

## Steps

### 1. How to set the visual direction (question first)

Ask: "Jak chcesz ustalić kierunek wizualny?" with these options:

- **A. Zrzuty w Figmie.** You paste examples into a Figma page and I analyse them.
- **B. Linki, marka albo istniejący design system.** You give a brand book, a website, a Figma library or an app, and I read it.
- **C. Opis słowami.** You describe the mood, references and what to avoid.
- **D. Moja propozycja.** I propose a direction from the brief and the platform guidelines.
- Or their own way.

Recommend one in a sentence (for example D for a native iOS app with no brand yet, B when a brand exists). Then follow only the chosen path:

**A. Screenshots in Figma.** If the file has no `Inspiracje` page, propose adding one with two empty labelled frames, "Podoba mi się" and "Nie podoba mi się", and add it after "tak" (writing to Figma is in beta and needs the right seat; if you cannot write, give numbered steps to add it by hand). Ask them to paste 3–6 liked and 1–3 disliked examples, with a word on why if they know; the person pastes them, because the Figma MCP write tool cannot add new images. When they say it is done, read each frame separately (a screenshot per frame, never the whole file; mind the Figma rate limits in `CLAUDE.md`). Without Figma, accept the images in the conversation.

**B. Links, brand, design system.** Read what they point to (one page or one library at a time). Note what is fixed (logo, colours, type, tone) and what is open.

**C. Words.** Ask for 3–5 adjectives, 1–3 products or places they like, and what to avoid. Ask one follow-up if the words conflict (for example "minimalistyczny" and "bogaty").

**D. Proposal.** Base it on the JTBD, the users, the platform guidelines and the accessibility level. Say plainly that it is your proposal, not their taste.

For every path, show the result in 5–8 plain bullets: layout and density, type, colour and contrast, imagery and icons, shape (radii, borders, depth), motion, tone of copy, and what to avoid. After their corrections, write it to `BRIEF.md` under "Gust i kierunek wizualny" (the coordinator reserved this section).

### 2. Platform guidelines

Ask which guidelines apply if the brief does not say. Defaults:

- **iOS (Apple Human Interface Guidelines):** native components and navigation patterns first; SF Symbols for icons; system text styles with Dynamic Type; safe areas; touch targets at least 44×44 pt; light and dark appearance; respect Reduce Motion and Increase Contrast. A custom component replaces a native one only with a reason recorded as a decision.
- **Web:** semantic HTML elements, a visible focus state, layouts that work from 320 px wide, targets at least 24×24 CSS px (WCAG 2.2 AA), `prefers-color-scheme` and `prefers-reduced-motion`.

Check the current guideline pages before stating details that may have changed. Keep native iOS and web as separate implementations: shared principles, not shared code.

### 3. Visual direction proposal

Propose one direction (not a menu) that follows step 1 and step 2: type scale, colour roles, spacing rhythm, shape, iconography, motion, copy tone, each with one line of "dlaczego", tied to the brief. Ask whether they want it shown as a sample screen in Figma, in code, or only described; follow the answer. Hard values are fine at this point (rule 9). After approval, record the direction as a decision.

### 4. Tokens and design system

Ask where tokens should live: Figma variables (default when the project uses Figma), code, or both with one source of truth from `BRIEF.md`. If a design system or library already exists, use it and propose only what is missing.

Propose the structure in one message:

- **Primitive tokens:** raw values (colour palette, type sizes, spacing scale, radii, shadows, durations).
- **Semantic tokens:** roles that screens use, for example `color/background/primary`, `color/text/secondary`, `color/border/focus`, `space/inset/m`, `radius/control`. Screens use only semantic tokens.
- **Modes:** light and dark (iOS: also increased contrast if they want it).
- **Contrast:** compute every text and icon pair against its background in each mode and show a table: pair, ratio, required ratio from the recorded level, pass or fail. A failing pair is a question, never a silent tweak.
- **Components:** list the components the screens need, each with its states (default, pressed or hover, focused, disabled, loading, error, selected where relevant) and its tokens.

Create the variables, styles or code token file only after "tak". From hi-fi on, rule 9 applies: a missing token is a question.

### 5. Anti-generic check

Check every hi-fi screen against this list. A deliberate exception is fine when it follows the visual direction; record it.

1. A default purple or blue-to-violet gradient with no link to the brand.
2. A centred hero, then three equal cards with icons, as the default layout.
3. Emoji or random icon sets instead of one icon family (on iOS: SF Symbols).
4. One font at one weight everywhere, with no clear type hierarchy.
5. The same large radius, soft shadow and glass blur on everything.
6. Placeholder copy ("Lorem ipsum", "Welcome to the app", "Unlock your potential") instead of real content.
7. Decoration that carries no information: blobs, sparkles, random 3D shapes.
8. Equal spacing everywhere, so nothing groups.
9. Colour used only for decoration while status and actions have no consistent colour role.
10. A web layout pasted into iOS (or the reverse): hamburger menus, hover-only actions, non-native navigation.

### 6. Gate

Show at the stage gate: the visual direction, the platform rules applied, the token structure with the contrast table, the component list, the anti-generic result, and the open assumptions. Wait for "tak", then end with the step report; the coordinator closes the stage.

## Command: "przegląd UI"

A review of a screen, a component or a Figma frame the person names, in the coordinator's error-review format. Read one frame at a time. Check:

1. Token use: values bound to variables or tokens (read the variable definitions for the frame); raw values in hi-fi are findings unless an exception is recorded.
2. States: the states required for this screen in `PLAN.md` exist.
3. Contrast and target size against the level in `DECISIONS.md`, computed from values.
4. Platform guidelines from step 2.
5. The anti-generic list from step 5.
6. The visual direction in `BRIEF.md`.

Each finding has evidence (Figma node or file and line) and what it affects. Zero findings is a valid result.

## Red flags

| Thought | Do instead |
| --- | --- |
| "They will want to paste inspirations" | Ask how they want to set the direction |
| "I'll create the Inspiracje page now, just in case" | Only when they choose screenshots |
| "This colour looks accessible" | Compute the ratio |
| "A hex value is quicker here" | In hi-fi, rule 9: ask for or propose a token |
| "A custom control looks nicer than the native one" | Native first; a custom one needs a recorded reason |
| "I'll read the whole Figma file to understand the style" | One frame at a time |
| "A style guide document would help" | Rule 12: tokens live in Figma or code, the direction in `BRIEF.md` |
| "I'll mock up the hi-fi screen to show the direction" | Rule 13: hi-fi only after the direction and tokens gates; a sample only if they chose it in step 3 |
