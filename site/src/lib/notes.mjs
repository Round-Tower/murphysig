// Signed: Kev + claude-opus-5-6, 2026-12-28
// Format: MurphySig v0.4 (https://murphysig.dev/spec)
// Prior: Unknown (new file)
// Context: Turns a quoted comment block (data/notes.json, written by
// scripts/pull_notes.py) into readable paragraphs. The words are never edited:
// comment marks come off, wrapped lines rejoin, and each labelled field starts
// a paragraph. A highlight must be found word for word or the build fails, so
// the page can't mark something the signature doesn't say.
// Confidence: 0.9

const MARK = /^\s*(?:#+|\/\/+|\*+)\s*/;
const FIELD = /^(Signed|Format|Prior|Context|Intent|Confidence|Open|Review(?:ed)?):/;

/** Comment lines -> paragraphs of plain text. */
export function paragraphs(lines) {
  const out = [];
  for (const line of lines.map((l) => l.replace(MARK, "").trim())) {
    if (!line) continue;
    if (out.length === 0 || FIELD.test(line)) out.push(line);
    else out[out.length - 1] += ` ${line}`;
  }
  return out;
}

/** Paragraphs -> [{label, parts: [{text, doubt}]}], or throws on a phrase that isn't there. */
export function highlight(paras, phrases) {
  const missing = new Set(phrases);
  const result = paras.map((para) => {
    const label = para.match(FIELD)?.[0] ?? "";
    let parts = [{ text: para.slice(label.length), doubt: false }];
    for (const phrase of phrases) {
      parts = parts.flatMap((part) => {
        const at = part.doubt ? -1 : part.text.indexOf(phrase);
        if (at < 0) return [part];
        missing.delete(phrase);
        return [
          { text: part.text.slice(0, at), doubt: false },
          { text: phrase, doubt: true },
          { text: part.text.slice(at + phrase.length), doubt: false },
        ].filter((p) => p.text);
      });
    }
    return { label, parts };
  });
  if (missing.size) throw new Error(`not in the signature: ${[...missing].join(" | ")}`);
  return result;
}
