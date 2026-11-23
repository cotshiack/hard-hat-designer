# Figma scan: measured tells

A read-only check of drawn frames for the tells that can be counted. Run it with the Figma `use_figma` tool on each variant's Section (or a screen frame) before the screenshot critique, and in your own pass at the gate. It changes nothing in the file. Replace `ROOT_IDS` with the node ids to check.

```js
const ROOT_IDS = ["1:2"];
const out = { fonts: {}, sizes: {}, radii: {}, shadows: 0, blurs: 0, gradients: 0, rawColours: 0, boundColours: 0, eyebrows: [], emoji: [], texts: 0, nodes: 0 };
const emojiRe = /\p{Extended_Pictographic}/u;
function solidPaints(node, key) {
  const paints = node[key];
  if (!Array.isArray(paints)) return;
  paints.forEach((p, i) => {
    if (p.visible === false) return;
    if (p.type && p.type.startsWith("GRADIENT")) out.gradients++;
    if (p.type === "SOLID") {
      const bound = node.boundVariables && node.boundVariables[key] && node.boundVariables[key][i];
      bound ? out.boundColours++ : out.rawColours++;
    }
  });
}
function walk(node) {
  out.nodes++;
  if ("cornerRadius" in node && typeof node.cornerRadius === "number" && node.cornerRadius > 0) {
    out.radii[node.cornerRadius] = (out.radii[node.cornerRadius] || 0) + 1;
  }
  if ("effects" in node && Array.isArray(node.effects)) {
    for (const e of node.effects) {
      if (e.visible === false) continue;
      if (e.type === "DROP_SHADOW") out.shadows++;
      if (e.type === "BACKGROUND_BLUR") out.blurs++;
    }
  }
  if ("fills" in node) solidPaints(node, "fills");
  if ("strokes" in node) solidPaints(node, "strokes");
  if (node.type === "TEXT") {
    out.texts++;
    for (const s of node.getStyledTextSegments(["fontName", "fontSize", "textCase"])) {
      const f = s.fontName.family + " " + s.fontName.style;
      out.fonts[f] = (out.fonts[f] || 0) + 1;
      out.sizes[s.fontSize] = (out.sizes[s.fontSize] || 0) + 1;
      if (s.textCase === "UPPER" && s.fontSize <= 13 && out.eyebrows.length < 10) out.eyebrows.push(node.name + ": " + s.characters.slice(0, 30));
    }
    if (emojiRe.test(node.characters) && out.emoji.length < 10) out.emoji.push(node.name + ": " + node.characters.slice(0, 30));
  }
  if ("children" in node) node.children.forEach(walk);
}
for (const id of ROOT_IDS) {
  const n = await figma.getNodeByIdAsync(id);
  if (n) walk(n);
}
const families = [...new Set(Object.keys(out.fonts).map(f => f.split(" ").slice(0, -1).join(" ")))];
const sizes = Object.keys(out.sizes).map(Number).sort((a, b) => a - b);
const nearSizes = sizes.filter((s, i) => i > 0 && s - sizes[i - 1] <= 2);
const radiusTotal = Object.values(out.radii).reduce((a, b) => a + b, 0);
const topRadius = Object.entries(out.radii).sort((a, b) => b[1] - a[1])[0];
const flags = [];
if (families.length === 1 && families[0] === "Inter") flags.push("Only Inter: Figma's default, not a decision");
if (nearSizes.length) flags.push("Font sizes within 2 px of each other: " + nearSizes.join(", "));
if (topRadius && radiusTotal >= 5 && topRadius[1] / radiusTotal > 0.8) flags.push("One radius (" + topRadius[0] + ") on " + topRadius[1] + " of " + radiusTotal + " rounded layers");
if (out.shadows >= 5) flags.push(out.shadows + " drop shadows");
if (out.blurs) flags.push(out.blurs + " background blurs");
if (out.gradients) flags.push(out.gradients + " gradient paints");
if (out.rawColours) flags.push(out.rawColours + " colours not bound to variables");
if (out.eyebrows.length) flags.push("Small uppercase labels: " + out.eyebrows.join(" | "));
if (out.emoji.length) flags.push("Emoji in text: " + out.emoji.join(" | "));
return { flags, families, sizes, radii: out.radii, nodes: out.nodes, texts: out.texts };
```

Read the result as evidence, not as a verdict: a flag is a question ("is this a decision of the direction?"). A deliberate choice recorded in the direction passes; a default does not. Report flags with the node names in the review-report format, and fix defaults before the screenshot critique.
