// node test_numbers.mjs - the next-word numbers match data.json at temperature 1.0
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
const html = readFileSync(new URL("./index.html", import.meta.url), "utf8");
const data = JSON.parse(html.match(/<script id="data" type="application\/json">(.*?)<\/script>/s)[1]);
const m = { exports: {} };
new Function("module", html.match(/<script>([\s\S]*?)<\/script>/)[1])(m);
const { nextWordDist } = m.exports;
assert.equal(typeof nextWordDist, "function", "page must export nextWordDist");
const sum = a => a.reduce((x, y) => x + y, 0);
for (const item of data.next_word) {
  const d = nextWordDist(item, 1);
  const top = d.ranked.slice(0, 10);
  top.forEach((r, i) => {
    const real = item.candidates.find(c => c.token === r.token).prob;
    assert.ok(Math.abs(r.p - real) < 0.0005, `${item.prompt} ${JSON.stringify(r.token)}: ${r.p} vs ${real}`);
  });
  const expectRest = 1 - sum(item.candidates.slice(0, 10).map(c => c.prob));
  const shownRest = 1 - sum(top.map(r => r.p));
  assert.ok(Math.abs(shownRest - expectRest) < 0.001, `${item.prompt} everything else`);
  assert.ok(Math.abs(sum(d.ranked.map(r => r.p)) + d.rest - 1) < 1e-9, "sums to 1");
  const cold = nextWordDist(item, 0.5).ranked[0].p, hot = nextWordDist(item, 2).ranked[0].p;
  assert.ok(cold > d.ranked[0].p && d.ranked[0].p > hot, "temperature sharpens/flattens top word");
}

// Exact at other settings: the favourite word's share matches the model's full-vocabulary value.
// compute.py stores that value (top_exact) from the whole vocabulary, separately from the
// top-50 list and the "rest" numbers the page works from.
for (const item of data.next_word) {
  const cold = item.top_exact["0.2"], hot = item.top_exact["2.0"];
  assert.ok(cold > 0 && cold <= 1 && hot > 0 && hot < cold, item.prompt);
  assert.ok(Math.abs(nextWordDist(item, 0.2).ranked[0].p - cold) < 0.0005, item.prompt + " at 0.2");
  assert.ok(Math.abs(nextWordDist(item, 2).ranked[0].p - hot) < 0.0005, item.prompt + " at 2.0");
  assert.equal(Object.keys(item.rest).length, 19);
}

// G6: the visible bars (top 10, the guessed word if it ranks 11-50, and "everything else")
// never add up to more than 100%.
const { nextWordBars, clearCaption, firstWordNote, guessMessage } = m.exports;
assert.equal(typeof nextWordBars, "function", "page must export nextWordBars");
for (const item of data.next_word) {
  for (const t of [0.2, 0.5, 1, 1.5, 2]) {
    const ranked = nextWordDist(item, t).ranked;
    for (const gi of [-1, 0, 9, 10, 25, 49]) {
      const bars = nextWordBars(ranked, gi);
      const total = sum(bars.rows.map(r => r.p)) + bars.rest;
      assert.ok(total <= 1 + 1e-9, `${item.prompt} t=${t} gi=${gi}: bars add to ${total}`);
      assert.ok(Math.abs(total - 1) < 1e-9, `${item.prompt} t=${t} gi=${gi}: bars should add to 100%, got ${total}`);
      assert.ok(bars.rest >= 0);
      assert.equal(bars.rows.length, gi >= 10 ? 11 : 10);
      if (gi >= 0) assert.ok(bars.rows.some(r => r.hit && r.token === ranked[gi].token));
    }
  }
}

// G3/G4: Part B caption and first-word note are built from data.json.
const paris = data.attention[2];
const cap = clearCaption(paris);
const germany = paris.next_word[0];
assert.equal(germany.token, " Germany");
const sharePct = Math.round(m.exports.focusShare(paris) * 100);
assert.equal(cap, `About ${sharePct}% of the last word's attention (setting aside the first word) goes to 'Berlin', and the model's next word here is 'Germany' (${germany.prob > 0.995 ? (germany.prob * 100).toFixed(1) : Math.round(germany.prob * 100)}%). The attention fits the right answer, but it is not proof of why.`);
const f = paris.focus;
const full = m.exports.attnRow(paris, f.layer, f.from, true);
const note = firstWordNote(paris);
assert.equal(note, `Here the first word is 'Paris'. Tick 'Include the first word' and 'in' puts ${Math.round(full[0] * 100)}% on 'Paris' and ${Math.round(full[f.to] * 100)}% on 'Berlin'. In these sentences the resting place is the first word, so we set it aside.`);
assert.ok(note.includes("73% on 'Paris'") && note.includes("11% on 'Berlin'"), note);

// G8: a guess outside the top 50 is echoed back, with a full stop.
assert.equal(guessMessage("zebra", [], -1), "Your word \"zebra\" is not in the model's top 50.");

// Part A: at the shared focus layer the last word looks more at the object the model then names.
const { predictSummary, predictBars } = m.exports;
assert.equal(typeof predictSummary, "function", "page must export predictSummary");
const pb = predictSummary(data.attention[0], false), ps = predictSummary(data.attention[1], false);
assert.ok(pb.trophy > pb.suitcase && pb.next.token === " trophy", "big: trophy");
assert.ok(ps.suitcase > ps.trophy && ps.next.token === " suitcase", "small: suitcase");
assert.equal(pb.layer, ps.layer);
assert.deepEqual([pb.trophy, pb.suitcase, ps.trophy, ps.suitcase].map(v => Math.round(v * 100)), [24, 3, 7, 38]);
for (const k of [0, 1]) {
  const bars = predictBars(data.attention[k], false);
  assert.ok(bars.length >= 6 && bars.length <= 8);
  for (const t of [" trophy", " suitcase"]) assert.ok(bars.some(r => r.token === t), t);
  assert.ok(sum(bars.map(r => r.p)) <= 1 + 1e-9);
}
// In the early layers the two sentences look the same to the last word (the page says so).
for (let L = 0; L < 8; L++) {
  const rb = m.exports.attnRow(data.attention[0], L, data.attention[0].focus.from, false);
  const rs = m.exports.attnRow(data.attention[1], L, data.attention[1].focus.from, false);
  for (const t of [" trophy", " suitcase"]) {
    const j = data.attention[0].tokens.indexOf(t);
    assert.ok(Math.abs(rb[j] - rs[j]) < 0.02, `layer ${L + 1} ${t}`);
  }
}

// Blank lines (__, ____, ______) fold into one row; the total share does not change.
const { foldBlanks } = m.exports;
for (const item of data.next_word) {
  const ranked = nextWordDist(item, 1).ranked, folded = foldBlanks(ranked);
  assert.ok(Math.abs(sum(ranked.map(r => r.p)) - sum(folded.map(r => r.p))) < 1e-9, item.prompt);
  assert.ok(folded.filter(r => /^_+$/.test(r.token.trim())).length === 0, item.prompt);
  assert.ok(folded.filter(r => r.blank).length <= 1, item.prompt);
  for (let i = 1; i < folded.length; i++) assert.ok(folded[i - 1].p >= folded[i].p, item.prompt);
}

console.log("numbers OK");
