# lessons/01-what-is-ai/explorer/test_page.py
"""python3 test_page.py - the page embeds exactly data.json and makes no network requests."""
import json, pathlib, re, unittest

HERE = pathlib.Path(__file__).parent
HTML = (HERE / "index.html").read_text(encoding="utf-8")


class Page(unittest.TestCase):
    def test_embedded_data_matches(self):
        m = re.search(r'<script id="data" type="application/json">(.*?)</script>', HTML, re.S)
        self.assertIsNotNone(m)
        self.assertEqual(json.loads(m.group(1)), json.loads((HERE / "data.json").read_text(encoding="utf-8")))

    def test_embedded_data_is_ascii(self):
        m = re.search(r'<script id="data" type="application/json">(.*?)</script>', HTML, re.S)
        self.assertTrue(m.group(1).isascii())

    def test_no_network(self):
        page = re.sub(r'<script id="data" type="application/json">.*?</script>', "", HTML, flags=re.S)
        page = re.sub(r'<script id="merges" type="application/octet-stream">.*?</script>', "", page, flags=re.S)
        for pattern in (r"https?://", r"\bfetch\(", r"XMLHttpRequest", r"<link[^>]+href=", r"<script[^>]+src="):
            self.assertIsNone(re.search(pattern, page), pattern)

    def test_no_literal_em_dash(self):
        self.assertNotIn(chr(0x2014), HTML)

    def test_has_three_activities(self):
        for anchor in ('id="next-word"', 'id="tokens"', 'id="attention"'):
            self.assertIn(anchor, HTML)

    def test_mobile_viewport(self):
        self.assertIn('name="viewport"', HTML)
        self.assertRegex(HTML, r"@media\s*\(max-width:\s*600px\)")

    def test_attention_wording(self):
        self.assertIn("Include the first word", HTML)
        self.assertIn("It is not proof that the model understands the sentence.", HTML)

    def test_trophy_takeaway_wording(self):
        self.assertIn("two things change together: where the last word looks, and the word the model writes next.", HTML)
        self.assertIn("in the early layers the two sentences look the same, and the difference only appears late", HTML)
        self.assertIn("Try the slider in part C", HTML)
        self.assertNotIn("whatever word comes first", HTML)
        self.assertIn("The two percentages measure different things, so they do not match.", HTML)

    def test_small_model_comparison(self):
        m = re.search(r'<script id="small" type="application/json">(.*?)</script>', HTML, re.S)
        self.assertIsNotNone(m)
        self.assertTrue(m.group(1).isascii())
        self.assertEqual(json.loads(m.group(1)), json.loads((HERE / "small_model.json").read_text(encoding="utf-8")))
        self.assertIn("Looking at a word is not the same as understanding the sentence.", HTML)

    def test_part_b_not_causal(self):
        self.assertNotIn("helps the model predict", HTML)
        self.assertIn("The attention fits the right answer, but it is not proof of why.", HTML)

    def test_temperature_estimate_wording(self):
        self.assertIn("Every setting shows the model's real numbers.", HTML)
        self.assertNotIn("estimate", HTML)

    def test_enter_reveals(self):
        self.assertRegex(HTML, r'guess\.addEventListener\("keydown"')

    def test_attention_sentences_embedded(self):
        data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["attention"]), 3)
        self.assertIn("Paris is in France and Berlin is in", [a["sentence"] for a in data["attention"]])


if __name__ == "__main__":
    unittest.main()
