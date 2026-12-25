# lessons/01-what-is-ai/explorer/test_data.py
"""Checks data.json is well formed. Stdlib only: python3 test_data.py"""
import datetime, json, math, pathlib, unittest

HERE = pathlib.Path(__file__).parent
RAW = (HERE / "data.json").read_text(encoding="utf-8")
DATA = json.loads(RAW)
CHOICE = json.loads((HERE / "choose_example_results.json").read_text(encoding="utf-8"))

PROMPTS = [
    "The best way to start a small business is to",
    "Our quarterly sales were up, so the board decided to",
    "The customer was angry because the package",
    "The capital of France is",
    "Two plus two equals",
    "Once upon a time, there was a",
    "Roses are red, violets are",
    "The first president of the United States was",
    "The opposite of hot is",
    "To get a refund, the customer must",
    "The 2030 World Cup final was won by",
    "The word strawberry contains the letter r exactly",
]
TOKEN_TEXTS = [
    "The best way to start a small business is to",
    "Revenue grew 12.5% to $3,450,000 in Q3.",
    "Contact me at jane.doe@example.com",
    "strawberry",
    "Strawberry STRAWBERRY strawberries",
    "El cliente quiere un reembolso.",
    "antidisestablishmentarianism",
    "I can't believe it's not butter!",
]
TROPHY = [
    "I couldn't fit the trophy in the suitcase because it was too big. To be clear, what was too big was the",
    "I couldn't fit the trophy in the suitcase because it was too small. To be clear, what was too small was the",
]


class DataShape(unittest.TestCase):
    def test_header(self):
        self.assertEqual(DATA["model"], "Qwen/Qwen2.5-7B-Instruct")
        self.assertRegex(DATA["revision"], r"^[0-9a-f]{40}$")

    def test_next_word(self):
        self.assertGreaterEqual(len(DATA["next_word"]), 6)
        for item in DATA["next_word"]:
            c = item["candidates"]
            self.assertEqual(len(c), 50)
            logits = [x["logit"] for x in c]
            self.assertEqual(logits, sorted(logits, reverse=True))
            self.assertLessEqual(sum(x["prob"] for x in c), 1.0 + 1e-6)
            self.assertTrue(all(0 < x["prob"] < 1 for x in c))

    def test_tokens(self):
        self.assertGreaterEqual(len(DATA["tokens"]), 8)
        for item in DATA["tokens"]:
            self.assertEqual("".join(item["pieces"]), item["text"])
            self.assertEqual(item["count"], len(item["pieces"]))

    def test_attention(self):
        self.assertEqual(len(DATA["attention"]), 3)
        for item in DATA["attention"]:
            n = len(item["tokens"])
            self.assertGreater(len(item["layers"]), 1)
            for layer in item["layers"]:
                self.assertEqual(len(layer), n)
                for i, row in enumerate(layer):
                    self.assertEqual(len(row), n)
                    self.assertTrue(math.isclose(sum(row), 1.0, abs_tol=0.01))
                    self.assertTrue(all(v == 0 for v in row[i + 1:]))  # causal: no looking ahead

    def test_exact_inputs(self):
        self.assertEqual([x["prompt"] for x in DATA["next_word"]], PROMPTS)
        self.assertEqual([x["text"] for x in DATA["tokens"]], TOKEN_TEXTS)
        sents = [x["sentence"] for x in DATA["attention"]]
        self.assertEqual(sents[:2], TROPHY)
        self.assertEqual(len(sents), 3)
        self.assertEqual(sents[2], CHOICE["winner"]["sentence"])

    def test_next_word_extra(self):
        sums = []
        for item in DATA["next_word"]:
            c = item["candidates"]
            probs = [x["prob"] for x in c]
            self.assertEqual(probs, sorted(probs, reverse=True))
            self.assertEqual(len({x["token"] for x in c}), 50)
            sums.append(sum(probs))
        self.assertTrue(any(v < 0.999 for v in sums))

    def test_generated_is_iso_date(self):
        datetime.date.fromisoformat(DATA["generated"])

    def test_attention_extra(self):
        for item in DATA["attention"]:
            self.assertEqual("".join(item["tokens"]), item["sentence"])
            self.assertEqual(len(item["layers"]), 28)
            f = item["focus"]
            n = len(item["tokens"])
            self.assertTrue(0 <= f["to"] < f["from"] < n)
            self.assertTrue(0 <= f["layer"] < len(item["layers"]))
            self.assertTrue(f["label"].strip())
        big, small = DATA["attention"][0], DATA["attention"][1]
        # the last word looks back at the object the model is about to name, at one shared layer
        for a, want in ((big, " trophy"), (small, " suitcase")):
            self.assertEqual(a["focus"]["from"], len(a["tokens"]) - 1)
            self.assertEqual(a["tokens"][a["focus"]["to"]], want)
            self.assertEqual(a["next_word"][0]["token"], want)
        self.assertEqual(big["focus"]["layer"], small["focus"]["layer"])
        win = CHOICE["winner"]
        ex = DATA["attention"][2]
        self.assertEqual(ex["focus"]["from"], win["source_index"])
        self.assertEqual(ex["focus"]["to"], win["target_index"])
        self.assertEqual(ex["focus"]["layer"], win["layer"])
        # the two trophy sentences share every token before the first "big"/"small", so those rows match
        first = big["tokens"].index(" big")
        self.assertEqual(small["tokens"].index(" small"), first)
        for lb, ls in zip(big["layers"], small["layers"]):
            self.assertEqual(lb[:first], ls[:first])

    def test_second_token_is_not_a_resting_place(self):
        # the page only sets the first word aside, so no sentence may park attention on its second word
        for item in DATA["attention"]:
            src = item["focus"]["from"]
            share = sum(layer[src][1] for layer in item["layers"]) / len(item["layers"])
            self.assertLess(share, 0.2, item["sentence"])

    def trophy_lead(self, k, layer):
        # how far the right object leads the other one, for the last word, first word set aside
        item = DATA["attention"][k]
        row = item["layers"][layer][item["focus"]["from"]]
        total = sum(row[1:item["focus"]["from"] + 1])
        want, other = (" trophy", " suitcase") if k == 0 else (" suitcase", " trophy")
        return (row[item["tokens"].index(want)] - row[item["tokens"].index(other)]) / total

    def test_part_a_layer_is_the_clearest(self):
        # the page says "where the switch is clearest": the weaker sentence's lead peaks at the focus layer
        n = len(DATA["attention"][0]["layers"])
        weaker = [min(self.trophy_lead(0, L), self.trophy_lead(1, L)) for L in range(n)]
        self.assertEqual(weaker.index(max(weaker)), DATA["attention"][0]["focus"]["layer"])
        self.assertGreater(max(weaker), 0.15)

    def test_part_a_difference_appears_late(self):
        # the page says the early layers look the same and the difference only appears late
        big, small = DATA["attention"][0], DATA["attention"][1]
        src = big["focus"]["from"]
        def gap(L):
            out = 0
            for t in (" trophy", " suitcase"):
                j = big["tokens"].index(t)
                rb, rs = big["layers"][L][src], small["layers"][L][src]
                out = max(out, abs(rb[j] / sum(rb[1:src + 1]) - rs[j] / sum(rs[1:src + 1])))
            return out
        self.assertLess(max(gap(L) for L in range(8)), 0.02)
        self.assertLess(max(gap(L) for L in range(16)), 0.05)
        self.assertGreater(gap(big["focus"]["layer"]), 0.15)

    def test_embedding(self):
        e = DATA["embedding"]
        self.assertEqual(e["word"], "refund")
        self.assertEqual(e["size"], 3584)
        self.assertEqual(len(e["first"]), 8)
        self.assertEqual(e["words"], ["refund", "invoice", "receipt", "payment", "apple", "pear"])
        sim = e["similarity"]
        for i in range(6):
            self.assertEqual(sim[i][i], 1.0)
            for j in range(6):
                self.assertEqual(sim[i][j], sim[j][i])
        # the slide's sketch: "refund" is nearer to the three money words than to the two fruits
        self.assertGreater(min(sim[0][1:4]), max(sim[0][4:6]))
        self.assertGreater(sim[4][5], max(sim[4][0:4]))
        self.assertEqual(round(DATA["parameters"] / 1e9, 1), 7.6)

    def test_slides_and_lesson_page_quote_the_data(self):
        lesson = pathlib.Path(__file__).resolve().parent.parent
        slides = (lesson / "slides.md").read_text(encoding="utf-8")
        readme = (lesson / "README.md").read_text(encoding="utf-8")
        e = DATA["embedding"]
        self.assertIn(", ".join(f"{v:.3f}" for v in e["first"][:4]), readme)
        for v in e["first"]:
            self.assertIn(f"{v:.3f}", slides)
        self.assertIn(f"{e['size']:,} numbers", slides)
        self.assertIn(f"{e['size']:,} numbers", readme)
        self.assertIn(f"{len(DATA['attention'][0]['layers'])} layers", readme)
        def top(prompt, token):
            item = next(x for x in DATA["next_word"] if x["prompt"] == prompt)
            return next(c["prob"] for c in item["candidates"] if c["token"] == token)
        for prompt, token in (("The word strawberry contains the letter r exactly", " once"),
                              ("The word strawberry contains the letter r exactly", " three"),
                              ("The 2030 World Cup final was won by", " Argentina"),
                              ("The capital of France is", " Paris"),
                              ("Two plus two equals", " four")):
            quoted = f"{top(prompt, token) * 100:.1f}%"
            self.assertIn(quoted, slides, (prompt, token))
            self.assertIn(quoted, readme, (prompt, token))
        for k in (0, 1):
            item = DATA["attention"][k]
            self.assertIn(f"({item['next_word'][0]['prob'] * 100:.1f}%)", readme)

    def test_small_model_comparison(self):
        """Part A's small model: it never switches, and the slides and lesson page quote it."""
        small = json.loads((pathlib.Path(__file__).parent / "small_model.json").read_text(encoding="utf-8"))
        lesson = pathlib.Path(__file__).resolve().parent.parent
        slides = (lesson / "slides.md").read_text(encoding="utf-8")
        readme = (lesson / "README.md").read_text(encoding="utf-8")
        self.assertEqual(small["model"], "Qwen/Qwen2.5-0.5B")
        self.assertEqual(round(small["parameters"] / 1e9, 1), 0.5)
        self.assertEqual(round(DATA["parameters"] / small["parameters"]), 15)
        self.assertEqual([s["sentence"] for s in small["sentences"]],
                         [a["sentence"] for a in DATA["attention"][:2]])
        big, little = small["sentences"]
        self.assertEqual(len(big["looks"]), small["layers"])
        # No layer looks more at trophy for "big" and more at suitcase for "small".
        for L in range(small["layers"]):
            self.assertFalse(big["looks"][L]["trophy"] > big["looks"][L]["suitcase"]
                             and little["looks"][L]["suitcase"] > little["looks"][L]["trophy"], L)
        # It never puts suitcase first, and the shown layer is where it looks hardest at the objects.
        self.assertNotEqual(little["next_word"][0]["token"].strip(), "suitcase")
        total = lambda L: sum(sum(s["looks"][L].values()) for s in small["sentences"])
        self.assertEqual(small["layer"], max(range(small["layers"]), key=total))
        self.assertIn(f"layer {small['layer'] + 1} of {small['layers']}", slides)
        self.assertIn(f"layer {small['layer'] + 1} of its {small['layers']} layers", readme)
        for s in small["sentences"]:
            look, nxt = s["looks"][small["layer"]], s["next_word"][0]
            self.assertIn(f"| {look['trophy'] * 100:.1f}% | {look['suitcase'] * 100:.1f}% | "
                          f"{nxt['token'].strip()} ({nxt['prob'] * 100:.1f}%) |", readme)
            self.assertIn(f"| **{look['trophy'] * 100:.0f}%** | {look['suitcase'] * 100:.0f}% | "
                          f"{nxt['token'].strip()} ({nxt['prob'] * 100:.0f}%) |", slides)
        self.assertIn(f"only {little['object_prob']['suitcase'] * 100:.1f}%", readme)

    def test_attention_next_word(self):
        for item in DATA["attention"]:
            nw = item["next_word"]
            self.assertEqual(len(nw), 5)
            probs = [x["prob"] for x in nw]
            self.assertEqual(probs, sorted(probs, reverse=True))
            self.assertTrue(all(0 < p < 1 for p in probs))
            self.assertTrue(all(isinstance(x["token"], str) and x["token"] for x in nw))
        self.assertEqual(DATA["attention"][2]["next_word"][0]["token"], " Germany")

    def test_focus_label_uses_page_layer_numbers(self):
        for item in DATA["attention"]:
            label = item["focus"]["label"]
            self.assertIn(f"layer {item['focus']['layer'] + 1}", label)
            self.assertNotIn(f"layer {item['focus']['layer']},", label)
            self.assertFalse(label.rstrip().endswith("?"), label)

    def test_ascii_only(self):
        self.assertTrue(RAW.isascii())


if __name__ == "__main__":
    unittest.main()
