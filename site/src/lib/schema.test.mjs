// Signed: Kev + claude-fable-5.2, 2026-12-04
// Format: MurphySig v0.4 (https://murphysig.dev/spec)
// Prior: Unknown (new file)
//
// Context: The home page's JSON-LD was a bare WebSite node with no publisher,
// so nothing machine-readable tied murphysig.dev to Round Tower, and the
// /about page pointed at a studio @id (#org) that round-tower.ie does not
// use (#organisation). Answer engines join entities on @id and sameAs; a
// mismatched id is a second, anonymous studio. These tests pin the join.
// Run with: node --test src/lib/
//
// Confidence: 0.8 - the ids were read off the live sites on 2026-12-04; that
// engines honour cross-site @id joins is their documented behaviour, unmeasured here.

import { test } from "node:test";
import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import {
  ROUND_TOWER_ID,
  SITE_DESCRIPTION,
  roundTower,
  homeSchema,
} from "./schema.mjs";

const SRC = fileURLToPath(new URL("..", import.meta.url));

const node = (type) => homeSchema()["@graph"].find((n) => n["@type"] === type);

test("the studio id is the one round-tower.ie declares for itself", () => {
  assert.equal(ROUND_TOWER_ID, "https://round-tower.ie/#organisation");
  assert.equal(roundTower()["@id"], ROUND_TOWER_ID);
});

test("the studio is named plainly and joined to its GitHub org", () => {
  const org = roundTower();
  assert.equal(org.name, "Round Tower");
  assert.equal(org.url, "https://round-tower.ie");
  assert.ok(org.sameAs.includes("https://github.com/Round-Tower"));
});

test("the home graph names Round Tower as publisher of the site", () => {
  assert.equal(node("WebSite").publisher["@id"], ROUND_TOWER_ID);
  assert.equal(node("Organization")["@id"], ROUND_TOWER_ID);
});

test("the site node carries the licence and the spec as its main entity", () => {
  const site = node("WebSite");
  assert.equal(site.license, "https://unlicense.org/");
  assert.equal(site.mainEntity["@id"], "https://murphysig.dev/spec/#article");
});

test("the repository is described as source code, not as the same thing as the site", () => {
  // sameAs says "this is that". A website is not its repository.
  const site = node("WebSite");
  assert.equal(site.sameAs, undefined);
  const code = node("SoftwareSourceCode");
  assert.equal(site.about["@id"], code["@id"]);
  assert.equal(code.codeRepository, "https://github.com/Round-Tower/murphysig");
  assert.equal(code.license, "https://unlicense.org/");
  assert.equal(code.publisher["@id"], ROUND_TOWER_ID);
});

test("the person on /about does not claim the studio's own links as his", () => {
  // The studio node carries sameAs github.com/Round-Tower and url round-tower.ie.
  // A Person in the same block listing both reads as one entity with the studio.
  const about = readFileSync(join(SRC, "pages/about.astro"), "utf8");
  const person = about.slice(about.indexOf('"@type": "Person"'), about.indexOf('"knowsAbout"'));
  const sameAs = person.slice(person.indexOf('"sameAs"'));
  assert.doesNotMatch(sameAs, /github\.com\/Round-Tower/);
  assert.doesNotMatch(sameAs, /"https:\/\/round-tower\.ie"/);
  assert.match(person, /"worksFor": roundTower\(\)/);
});

test("no layout or page keeps its own copy of the studio node", () => {
  // Two files carried "https://round-tower.ie/#org" and the name "Round-Tower";
  // round-tower.ie itself declares #organisation and "Round Tower".
  const stale = [];
  let scanned = 0;
  const walk = (dir) => {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      const path = join(dir, entry.name);
      if (entry.isDirectory()) walk(path);
      else if (/\.(astro|mjs|md)$/.test(entry.name) && !path.endsWith("schema.test.mjs")) {
        const text = readFileSync(path, "utf8");
        scanned += 1;
        if (text.includes("round-tower.ie/#org\"") || text.includes('"name": "Round-Tower"')) stale.push(path);
      }
    }
  };
  walk(SRC);
  assert.ok(scanned > 10, `only ${scanned} files scanned`);
  assert.deepEqual(stale, []);
});

test("the description says what MurphySig is for, in one meta-length sentence", () => {
  assert.match(SITE_DESCRIPTION, /provenance/);
  assert.match(SITE_DESCRIPTION, /\bAI\b/);
  assert.ok(SITE_DESCRIPTION.length <= 160, String(SITE_DESCRIPTION.length));
  assert.equal(node("WebSite").description, SITE_DESCRIPTION);
});

test("the read action still points at the spec", () => {
  assert.equal(
    node("WebSite").potentialAction.target,
    "https://murphysig.dev/spec"
  );
});
