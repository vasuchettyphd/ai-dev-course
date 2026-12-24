// node test_tokenizer.mjs - the page's tokenizer splits text exactly as the model's own does
import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";
import assert from "node:assert/strict";
const html = readFileSync(new URL("./index.html", import.meta.url), "utf8");
const data = JSON.parse(html.match(/<script id="data" type="application\/json">(.*?)<\/script>/s)[1]);
const b64 = html.match(/<script id="merges" type="application\/octet-stream">(.*?)<\/script>/s)[1];
const m = { exports: {} };
new Function("module", html.match(/<script>([\s\S]*?)<\/script>/)[1])(m);
const tokenize = m.exports.makeTokenizer(gunzipSync(Buffer.from(b64, "base64")).toString("utf8"));
// tokens_reference.json was written by the real tokenizer (transformers) at the pinned revision.
const ref = JSON.parse(readFileSync(new URL("./tokens_reference.json", import.meta.url), "utf8"));
let n = 0;
for (const t of [...data.tokens, ...ref]) {
  assert.deepEqual(tokenize(t.text), t.pieces, JSON.stringify(t.text));
  n++;
}
console.log("tokenizer OK, " + n + " texts");
