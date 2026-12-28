// Signed: Kev + claude-opus-5-6, 2026-12-28, Confidence 0.9, Prior: Unknown (new file)
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { highlight, paragraphs } from "./notes.mjs";

const lines = ["## Signed: Kev + m-1, 2026-01-01", "## Confidence: 0.6 — checked;", "## nobody has seen it."];

test("rejoins wrapped lines and starts a paragraph per field", () => {
  assert.deepEqual(paragraphs(lines), ["Signed: Kev + m-1, 2026-01-01", "Confidence: 0.6 — checked; nobody has seen it."]);
});

test("marks a phrase and loses no words", () => {
  const got = highlight(paragraphs(lines), ["nobody has seen it."]);
  assert.deepEqual(got[1].parts.at(-1), { text: "nobody has seen it.", doubt: true });
  assert.equal(got.map((p) => p.label + p.parts.map((x) => x.text).join("")).join("|"), paragraphs(lines).join("|"));
});

test("refuses a phrase the signature doesn't contain", () => {
  assert.throws(() => highlight(paragraphs(lines), ["all good"]), /not in the signature/);
});

test("every published note is comment lines only", () => {
  const notes = JSON.parse(readFileSync(new URL("../data/notes.json", import.meta.url), "utf8"));
  for (const n of notes) {
    assert.equal(n.lines.length, n.last - n.first + 1);
    for (const l of n.lines) assert.match(l, /^\s*(#|\/\/|\*)/);
  }
});
