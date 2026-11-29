// Parse Mermaid diagrams with mermaid.parse, for `qa validate` (QA-004).
//
// Reads a JSON array of {"id": string, "text": string} on stdin and writes a JSON array of
// {"id": string, "ok": boolean, "type": string | null, "error": string | null} on stdout, in the same order.
// Mermaid needs a DOM for some diagram types (DOMPurify), so a jsdom window is installed first.
// The versions of mermaid and jsdom are pinned in qa/package.json and qa/package-lock.json.

import { JSDOM } from "jsdom";

const dom = new JSDOM("<!doctype html><html><body></body></html>");
globalThis.window = dom.window;
globalThis.document = dom.window.document;

const { default: mermaid } = await import("mermaid");
mermaid.initialize({ startOnLoad: false });

const chunks = [];
for await (const chunk of process.stdin) {
  chunks.push(chunk);
}
const diagrams = JSON.parse(Buffer.concat(chunks).toString("utf8"));

const results = [];
for (const diagram of diagrams) {
  try {
    const parsed = await mermaid.parse(diagram.text);
    results.push({ id: diagram.id, ok: true, type: parsed ? parsed.diagramType : null, error: null });
  } catch (error) {
    const message = String((error && error.message) || error).split("\n").slice(0, 6).join("\n");
    results.push({ id: diagram.id, ok: false, type: null, error: message });
  }
}
process.stdout.write(JSON.stringify(results));
