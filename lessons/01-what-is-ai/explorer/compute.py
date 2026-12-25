"""Compute the real model data for the Lesson 1 explorer page.

Re-run (needs torch + transformers and about 16 GB of free memory; downloads
Qwen/Qwen2.5-7B-Instruct, about 15 GB):
    HF_HOME=<cache dir> <venv>/bin/python lessons/01-what-is-ai/explorer/compute.py

The model is the chat-tuned 7-billion-parameter Qwen 2.5. Every sentence is fed
to it as plain text, with no chat template, so the page shows the raw
next-token step. The arithmetic is float32 (see load_model in choose_example.py
for how that fits in about 18 GB of memory).

Versions used for the committed data.json (macOS arm64, Python 3.15):
    torch 2.16.0, transformers 5.27.1, tokenizers 0.23.3

The output (data.json) is committed. Students never run this script; the page
only reads data.json. Nothing in data.json is typed or edited by hand.
"""
import datetime
import json
import pathlib

import huggingface_hub
import torch
from choose_example import SECOND_TOKEN_LIMIT, best_share, load_model, renorm_row, second_token_share

MODEL = "Qwen/Qwen2.5-7B-Instruct"
HERE = pathlib.Path(__file__).parent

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
# The same sentence twice, with "big" and then "small". The model is about to name
# the thing that was too big (or too small), so its last word should look back at it.
TROPHY = ("I couldn't fit the trophy in the suitcase because it was too {a}. "
          "To be clear, what was too {a} was the")
ATTENTION_SENTENCES = [TROPHY.format(a="big"), TROPHY.format(a="small")]
TROPHY_TARGETS = [" trophy", " suitcase"]
# Third sentence: the winner picked by choose_example.py (see choose_example_results.json).
CHOICE = json.loads((HERE / "choose_example_results.json").read_text(encoding="utf-8"))["winner"]
ATTENTION_SENTENCES.append(CHOICE["sentence"])


def main():
    tok, model = load_model()
    # Resolved snapshot commit of the downloaded weights (transformers 5 no
    # longer exposes config._commit_hash).
    revision = pathlib.Path(
        huggingface_hub.try_to_load_from_cache(MODEL, "config.json")
    ).parent.name

    next_word = []
    with torch.no_grad():
        for prompt in PROMPTS:
            enc = tok(prompt, return_tensors="pt")
            logits = model(**enc).logits[0, -1].float()
            probs = torch.softmax(logits, dim=-1)
            top = torch.topk(logits, 50)
            cands = [
                {
                    "token": tok.decode([int(i)]),
                    "logit": round(float(logits[i]), 3),
                    "prob": round(float(probs[i]), 5),
                }
                for i in top.indices
            ]
            # Exact weight of every word outside the top 50 at each slider setting
            # (0.2 to 2.0): log of the sum of exp(logit / T) over those words.
            mask = torch.ones_like(logits, dtype=torch.bool)
            mask[top.indices] = False
            rest = {
                f"{t:.1f}": round(float(torch.logsumexp(logits[mask].double() / t, 0)), 4)
                for t in [round(0.2 + 0.1 * i, 1) for i in range(19)]
            }
            next_word.append({"prompt": prompt, "candidates": cands, "rest": rest})

    tokens = []
    for text in TOKEN_TEXTS:
        ids = tok(text, add_special_tokens=False).input_ids
        pieces = [tok.decode([i]) for i in ids]
        assert "".join(pieces) == text, text
        tokens.append({"text": text, "pieces": pieces, "count": len(pieces)})

    attention = []
    raws = []
    with torch.no_grad():
        for sentence in ATTENTION_SENTENCES:
            enc = tok(sentence, return_tensors="pt")
            out = model(**enc, output_attentions=True)
            pieces = [tok.decode([int(i)]) for i in enc.input_ids[0]]
            raw = [a[0].float().mean(dim=0).tolist() for a in out.attentions]
            assert second_token_share(raw, len(pieces) - 1) <= SECOND_TOKEN_LIMIT, sentence
            layers = [[[round(v, 4) for v in row] for row in mat] for mat in raw]
            # The model's top 5 next tokens after the full sentence (same
            # full-vocabulary softmax as the prompts above).
            probs = torch.softmax(out.logits[0, -1].float(), dim=-1)
            top5 = torch.topk(probs, 5)
            after = [{"token": tok.decode([int(i)]), "prob": round(float(probs[i]), 5)}
                     for i in top5.indices]
            raws.append(raw)
            attention.append({"sentence": sentence, "tokens": pieces, "layers": layers,
                              "next_word": after})

    # Trophy pair: one layer for both sentences, the one where the last word's lead
    # for the right object over the other object is largest in the weaker of the two
    # (first word set aside). Layer numbers in labels are 1-based, like the page's slider.
    def lead(k, L):
        pieces = attention[k]["tokens"]
        src = len(pieces) - 1
        shares = renorm_row(raws[k][L][src][: src + 1])
        want = pieces.index(TROPHY_TARGETS[k]) - 1
        other = pieces.index(TROPHY_TARGETS[1 - k]) - 1
        return shares[want] - shares[other]

    n_layers = len(raws[0])
    pair_layer = max(range(n_layers), key=lambda L: min(lead(0, L), lead(1, L)))
    for k in (0, 1):
        pieces = attention[k]["tokens"]
        src, tgt = len(pieces) - 1, pieces.index(TROPHY_TARGETS[k])
        attention[k]["focus"] = {
            "from": src, "to": tgt, "layer": pair_layer,
            "label": (f"The last word, {pieces[src].strip()!r}, looks back at "
                      f"{pieces[tgt].strip()!r} in layer {pair_layer + 1}."),
        }
    src, tgt = CHOICE["source_index"], CHOICE["target_index"]
    best = best_share(raws[2], src, tgt)
    assert best["layer"] == CHOICE["layer"], (best, CHOICE["layer"])
    pieces = attention[2]["tokens"]
    attention[2]["focus"] = {
        "from": src, "to": tgt, "layer": best["layer"],
        "label": (f"{pieces[src].strip()!r} pays attention to "
                  f"{pieces[tgt].strip()!r} in layer {best['layer'] + 1}."),
    }

    data = {
        "model": MODEL,
        "revision": revision,
        "generated": datetime.date.today().isoformat(),
        "next_word": next_word,
        "tokens": tokens,
        "attention": attention,
    }
    (HERE / "data.json").write_text(
        json.dumps(data, ensure_ascii=True, indent=1) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
