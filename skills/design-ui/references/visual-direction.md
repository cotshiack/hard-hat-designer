# Visual direction: the method

Read this at stage 5c, for the own direction and for the own layer on a kit. Left alone, a model designs the average of everything it has seen: the same font, the same palette, the same cards. Every step below exists to get past that average with a procedure, not with a list of "good" fonts or colours (a list of replacements becomes the next generic look).

Run direction work on the strongest model with high effort. If you know you run on a lighter model or low effort, say so once before designing: the result will be weaker and more generic.

## 1. Mode: where the ambition goes

Name the mode of the screens you are designing, in one line:

- **Task screens** (app UI, tools, settings, forms): ambition shows as precision. Familiar patterns and native components stay; the product's character lives in type, colour roles, content, imagery, empty and first-run states, and one signature element.
- **Persuade screens** (onboarding, paywall, landing page, App Store screenshots): full commitment, the idea carries the whole screen.

On iOS, the platform owns structure, navigation and controls. The open layer is tint, display type (a brand face in large titles and display moments; body and controls stay in SF with Dynamic Type), content and imagery, illustrations, empty states, custom content cells, the app icon and motion. Apple's kit with only the accent colour changed is the generic iOS look: the direction must show in the open layer.

## 2. Quality bar: references

Ask for 3–5 products or sites the person admires and one they dislike. If you can browse, add 3–5 yourself: the best current work in the product's category and in a neighbouring one (award galleries, curated collections, Apple Design Award winners for iOS). For each reference write one line on what to learn from it (the type scale, how photos are cropped, the density, one motion idea), never "make it like this". The references are the bar each variant is judged against at the end. Without browsing, say so and use the person's examples.

## 3. Inventory of the product's world

12–20 concrete things that belong only to this product and its users, from the brief and research:

- objects people handle, materials, tools, places, moments of use (a glance on the bus, an eight-hour shift), the words of the trade;
- the graphic traditions of that world, not only its objects: its printed matter, notation, signage, labels, publications, the screens its people already read daily (for a broth app: handwritten jar labels, an old cookbook's index, a butcher's price board).

Generic nouns ("users", "data", "items") do not count. When more than a third of the list is one material family (all kitchen objects), you stopped at the obvious; dig until it spans at least three families.

**Name the rut.** Write the look every product in this category ships (for example "green, leaves, rounded cards" for a plant app) and its predictable opposite (for example "dark, technical, one neon accent"). Both are excluded unless the person asks for them.

## 4. Idea sentence and the removal test

Each variant gets one sentence: **"[a thing from the inventory] becomes [a visual device]"**, for example "the jar label becomes the card shape and the type system", "simmer time becomes the colour scale of every screen".

- **An idea is structure, not decoration.** It changes the grid, the type, how pictures are used, the rhythm of the screen. Removal test: take the device away. If the screen does not change, it was an ornament; go back.
- **Competitor test.** Put the nearest competitor's name in the sentence and their logo on the screens. If both still fit, there is no idea yet.

## 5. Design plan before drawing

For each variant, write a compact plan before any frame:

- **Palette:** 4–6 named colours with hex values and their roles (ground, text, the one main action, status).
- **Type:** one or two families with roles and a clear scale (sizes and weights that step visibly). Choose the face for this product, and check that it is installed in Figma (`figma.listAvailableFontsAsync()`) and that its licence fits; never leave Figma's default (Inter) or the platform face as the display voice unless the person decided it. On iOS the display face sits beside SF, not instead of it.
- **Layout:** one-sentence concept and an ASCII sketch of the key screen; alignment and density.
- **Signature:** the one element that is memorable. Spend boldness there and keep the rest quiet.

**Review the plan against the rut** before drawing: would you write this plan for any app in the category? Check it against `tells.md`. Revise each part that is a default and say in one line what changed and why. Only then draw.

## 6. Variants

Default: three variants of the same 3–5 screens of the main flow, with real content. The person may ask for five (add a second safe and a second bold).

- **Safe:** close to the wireframes and the platform, restrained but specific: it still has an idea sentence.
- **In between:** a classic layout with one strong idea (a colour field, an unusual type scale, a signature shape).
- **Bold, dealt not imagined:** draw three directions at random from `directions.md` with a real random source (`python3 -c "import random; print(random.sample(range(1, 15), 3))"`), write the numbers down, pick the one that suits the users and moments of use, and commit. Redraw only for a reason you can state (it breaks the brand, the platform or accessibility). The direction is the device; the inventory is the content.

Changing colours and radius is not a variant. Two variants that read as the same design in different colours count as one.

Build each variant's plan as Figma variables first (one mode or collection per variant), so variants differ by tokens and the winner becomes the token set.

## 7. Look at the screens, not at your intentions

Judge each variant on screenshots (`get_screenshot` per frame), never on the node tree, and run the Figma scan from `figma-scan.md`. Answer in writing:

1. **One second.** Glance away: what did you see? One answer (a word, a figure, an object). "An app" means no focal point.
2. **Squint.** Text turns to grey bars: do two or three masses lead, or is everything medium?
3. **Cover the logo.** Could this be the competitor's product?
4. **Edges and space.** How many left edges? Related things close, unrelated far? Any accidental hole?
5. **Colour.** What holds most of the surface, what supports, where is the accent? An accent in ten places means nothing.
6. **Sameness.** Side by side, do two variants read as one design?
7. **Correctness.** Contrast, target sizes, the longest real string, the largest text size.
8. **The bar.** Next to the references: would a good studio show it? Could a designer explain every choice by the product, not by habit?

Fix in this order, because later steps cannot rescue earlier ones: idea, hierarchy, composition, type, colour, detail, motion. When removing a tell leaves a gap, fill it with the idea or enlarge what remains, never with a new ornament. At most three rounds; if a variant is still weak, say so when presenting it.

## 8. Present and close

Show the variants side by side with their idea sentences (and the drawn direction for the bold one), the plan in short and what each takes from the references. Collect what the person likes and dislikes in each; mixing is allowed. When one direction clearly wins (the person asks for changes in only one variant), propose closing the exploration before refining it: the others are labelled `(odrzucony)` and stay (rule 15), the winner's variables become the token base for stage 6.

Sources: adapted from Orbito's look-and-feel skill (uncool-pro/orbito, MIT), Impeccable (pbakaus/impeccable, Apache 2.0) and Anthropic's frontend-design skill.
