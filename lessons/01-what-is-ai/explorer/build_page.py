"""python3 build_page.py - embed data.json into index.template.html and write index.html."""
import base64, json, pathlib

HERE = pathlib.Path(__file__).parent
PLACEHOLDER = "__DATA__"
MERGES = "__MERGES__"
SMALL = "__SMALL__"


def build():
    data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    blob = json.dumps(data, separators=(",", ":"), ensure_ascii=True).replace("</", "<\\/")
    template = (HERE / "index.template.html").read_text(encoding="utf-8")
    assert template.count(PLACEHOLDER) == 1, "template must contain the __DATA__ placeholder exactly once"
    # The tokenizer's merge list (qwen-merges.txt.gz, from the model's own merges.txt) lets the
    # second tab split any text the reader types, with no network.
    assert template.count(MERGES) == 1, "template must contain the __MERGES__ placeholder exactly once"
    merges = base64.b64encode((HERE / "qwen-merges.txt.gz").read_bytes()).decode("ascii")
    # Part A's comparison: the same trophy test on a small model (small_model.json, from compute_small.py).
    assert template.count(SMALL) == 1, "template must contain the __SMALL__ placeholder exactly once"
    small = json.loads((HERE / "small_model.json").read_text(encoding="utf-8"))
    small_blob = json.dumps(small, separators=(",", ":"), ensure_ascii=True).replace("</", "<\\/")
    page = template.replace(PLACEHOLDER, blob).replace(SMALL, small_blob).replace(MERGES, merges)
    (HERE / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
    print("wrote index.html")
