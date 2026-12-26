"""python3 build.py - pull the animation's numbers out of the explorer's data.json and write index.html.

Every figure the animation shows comes from ../explorer/data.json (the real model's output):
the pieces of the first sentence, where its last word looks, its next-word odds, and the
next-word odds of the second sentence at every temperature setting.
"""
import json, math, pathlib, re

HERE = pathlib.Path(__file__).parent
DATA = json.loads((HERE.parent / "explorer" / "data.json").read_text(encoding="utf-8"))
SENTENCE = "Paris is in France and Berlin is in"
DICE = "Our quarterly sales were up, so the board decided to"
BLANK = "a blank"


def is_blank(tok):
    return re.fullmatch(r"_+", tok.strip()) is not None


def look():
    item = next(a for a in DATA["attention"] if a["sentence"] == SENTENCE)
    f = item["focus"]
    row = item["layers"][f["layer"]][f["from"]][: f["from"] + 1]
    rest = sum(row[1:])  # the first word is set aside, as on the explorer page
    shares = [None] + [w / rest for w in row[1:]]
    words, total = [], 0.0
    for n in item["next_word"][:3]:  # the top three; the rest go into "everything else"
        words.append({"word": BLANK if is_blank(n["token"]) else n["token"].strip(), "p": n["prob"]})
        total += n["prob"]
    words.append({"word": "everything else", "p": max(0.0, 1 - total)})
    return {"tokens": item["tokens"], "shares": shares, "next": words}


def dice():
    item = next(n for n in DATA["next_word"] if n["prompt"] == DICE)
    cands = item["candidates"]

    def dist(key):
        t = float(key)
        top = cands[0]["logit"] / t
        w = [math.exp(c["logit"] / t - top) for c in cands]
        z = sum(w) + math.exp(item["rest"][key] - top)
        folded = {}
        for c, x in zip(cands, w):
            name = BLANK if is_blank(c["token"]) else c["token"].strip()
            folded[name] = folded.get(name, 0.0) + x / z
        return folded

    base = dist("1.0")
    names = sorted(base, key=base.get, reverse=True)[:5]
    temps = sorted(item["rest"], key=float)
    table = []
    for key in temps:
        d = dist(key)
        row = [d[n] for n in names]
        table.append([round(x, 5) for x in row] + [round(max(0.0, 1 - sum(row)), 5)])
    return {"prompt": DICE, "names": names + ["everything else"], "temps": [float(k) for k in temps], "table": table}


def build():
    blob = {"model": DATA["model"], "size": DATA["embedding"]["size"], "look": look(), "dice": dice()}
    template = (HERE / "index.template.html").read_text(encoding="utf-8")
    assert template.count("__DATA__") == 1
    text = json.dumps(blob, separators=(",", ":"), ensure_ascii=True).replace("</", "<\\/")
    (HERE / "index.html").write_text(template.replace("__DATA__", text), encoding="utf-8")
    return blob


if __name__ == "__main__":
    b = build()
    print("wrote index.html")
    print(" look:", [(t.strip(), None if s is None else round(s, 2)) for t, s in zip(b["look"]["tokens"], b["look"]["shares"])])
    print(" next:", b["look"]["next"])
    i = b["dice"]["temps"].index(1.0)
    print(" dice:", list(zip(b["dice"]["names"], b["dice"]["table"][i])))
