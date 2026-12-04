// Signed: Kev + claude-fable-5.2, 2026-12-04
// Format: MurphySig v0.4 (https://murphysig.dev/spec)
// Prior: Unknown (new file). The studio node replaces two hand-kept copies,
// in MarkdownLayout.astro and about.astro, whose own provenance is in those files.
//
// Context: One place for the identity facts the site's JSON-LD repeats: who
// publishes MurphySig, and what the site says it is. Before this, the home
// page named no publisher at all, and the two pages that did name Round Tower
// used an @id (#org) and a spelling ("Round-Tower") that round-tower.ie does
// not use for itself, so a crawler joining on @id found two studios.
//
// Confidence: 0.8 - #organisation and "Round Tower" were read off
// round-tower.ie's own LocalBusiness node on 2026-12-04.
// Open: if round-tower.ie ever changes its @id this goes stale silently;
// nothing checks the two sites against each other.

export const SITE_URL = "https://murphysig.dev";

/** The @id round-tower.ie gives its own organisation node. */
export const ROUND_TOWER_ID = "https://round-tower.ie/#organisation";

export const SITE_DESCRIPTION =
  "MurphySig is a plain-language provenance convention for human-AI work: a comment block that records who made a file, with which model, and how sure they were.";

export function roundTower() {
  return {
    "@type": "Organization",
    "@id": ROUND_TOWER_ID,
    name: "Round Tower",
    url: "https://round-tower.ie",
    sameAs: ["https://github.com/Round-Tower"],
  };
}

/** JSON-LD for the home page: the site, what it is about, and who publishes it. */
export function homeSchema() {
  return {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebSite",
        "@id": `${SITE_URL}/#website`,
        name: "MurphySig",
        description: SITE_DESCRIPTION,
        url: SITE_URL,
        inLanguage: "en",
        license: "https://unlicense.org/",
        publisher: { "@id": ROUND_TOWER_ID },
        mainEntity: { "@id": `${SITE_URL}/spec/#article` },
        about: { "@id": `${SITE_URL}/#source` },
        potentialAction: {
          "@type": "ReadAction",
          target: `${SITE_URL}/spec`,
        },
      },
      {
        "@type": "SoftwareSourceCode",
        "@id": `${SITE_URL}/#source`,
        name: "MurphySig",
        description: "The MurphySig specification, the sig CLI and the benchmark.",
        codeRepository: "https://github.com/Round-Tower/murphysig",
        license: "https://unlicense.org/",
        publisher: { "@id": ROUND_TOWER_ID },
      },
      roundTower(),
    ],
  };
}
