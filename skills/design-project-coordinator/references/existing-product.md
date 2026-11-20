# Od tego, co istnieje (existing product)

Use this path when the project redesigns or continues a product that already exists: a previous version, a live app or site, a repo, a Figma file. It replaces "design from zero" with "keep what works, fix what is weak, redesign what fails". It runs after setup and before the UX phase, as stage 0b, owned by the coordinator with the auditor.

## 1. Gather (ask, then read)

Ask what exists and where, one item per message if needed: the code repo, the Figma file, screenshots or a TestFlight or App Store link, analytics, App Store reviews or support messages, known problems. Read only what the person points to. Screenshots the person attaches can go to Figma with the upload tool if they want them there.

## 2. Inventory (as-is)

Build the current state, without judging yet:

- Screens and their states, as they exist (from code, Figma or screenshots).
- Main flows as they work today.
- Visual system in use: colours, type, spacing, components, and whether they are tokens or raw values.
- Content and terms the product uses.

Propose it as the screen table for `PLAN.md` with the status "istniejący".

## 3. Audit

Run `design-audit` with the scope "istniejący produkt": heuristics, required states, accessibility at the level the person wants now, platform guidelines, token use. Add what users say (reviews, support) where it exists, quoted with its source. Never invent user problems (rule 14).

## 4. Keep, fix or redesign

For every screen and flow, propose one of three, each with evidence from the audit:

| Decision | Means | Enters stages |
| --- | --- | --- |
| Zostaw | Works; keep as it is (maybe move to tokens) | Only the token pass in the UI phase |
| Popraw | Structure is right; fix specific findings | The stage of each finding (for example missing states: stage 4) |
| Przeprojektuj | The structure fails its JTBD | Full UX and UI stages for that part |

Show it as one table; the person decides line by line. Record the result in `DECISIONS.md` and the statuses in `PLAN.md`.

## 5. Continue

The UX phase starts with the as-is flows and the decisions above, not from a blank page: problem and JTBD are still confirmed (stage 1), but IA, flows and wireframes change only where the decision is "popraw" or "przeprojektuj". The visual direction may keep the existing look, evolve it, or replace it; design-ui asks.
