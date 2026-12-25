"""Run part A's trophy test on a small model, for the comparison under part A.

Re-run (same environment as compute.py; downloads Qwen/Qwen2.5-0.5B, about 1 GB):
    HF_HOME=<cache dir> <venv>/bin/python lessons/01-what-is-ai/explorer/compute_small.py

Same two sentences, same measurement as compute.py: the last word's attention,
averaged over the heads, with the first word set aside and the rest rescaled to
sum to 1; and the model's next word from the full vocabulary. The model is the
half-billion-parameter Qwen 2.5, from the same family as the page's main model,
fed plain text, in float32.

The layer shown is the one where the last word puts the most attention on
"trophy" and "suitcase" together, added over the two sentences: the layer where
the small model looks hardest at the two objects.

The output (small_model.json) is committed, and build_page.py puts it in the
page. Nothing in it is typed or edited by hand.
"""
import datetime
import json
import pathlib

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from choose_example import renorm_row
from compute import ATTENTION_SENTENCES, TROPHY_TARGETS

MODEL = "Qwen/Qwen2.5-0.5B"
REVISION = "060db6499f32faf8b98477b0a26969ef7d8b9987"
HERE = pathlib.Path(__file__).parent


def main():
    tok = AutoTokenizer.from_pretrained(MODEL, revision=REVISION)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL, revision=REVISION, attn_implementation="eager", dtype=torch.float32)
    model.eval()
    sentences = []
    with torch.no_grad():
        for sentence in ATTENTION_SENTENCES[:2]:
            enc = tok(sentence, return_tensors="pt")
            out = model(**enc, output_attentions=True)
            pieces = [tok.decode([int(i)]) for i in enc.input_ids[0]]
            src = len(pieces) - 1
            probs = torch.softmax(out.logits[0, -1].float(), dim=-1)
            top5 = torch.topk(probs, 5)
            looks = []
            for att in out.attentions:
                shares = renorm_row(att[0].float().mean(dim=0)[src].tolist()[: src + 1])
                looks.append({t.strip(): round(shares[pieces.index(t) - 1], 4) for t in TROPHY_TARGETS})
            sentences.append({
                "sentence": sentence,
                "next_word": [{"token": tok.decode([int(i)]), "prob": round(float(probs[i]), 5)}
                              for i in top5.indices],
                "object_prob": {t.strip(): round(float(probs[tok(t, add_special_tokens=False).input_ids[0]]), 5)
                                for t in TROPHY_TARGETS},
                "looks": looks,
            })
    n_layers = len(sentences[0]["looks"])
    layer = max(range(n_layers), key=lambda L: sum(sum(s["looks"][L].values()) for s in sentences))
    data = {
        "model": MODEL,
        "revision": REVISION,
        "generated": datetime.date.today().isoformat(),
        "parameters": sum(p.numel() for p in model.parameters()),
        "layers": n_layers,
        "layer": layer,
        "sentences": sentences,
    }
    (HERE / "small_model.json").write_text(
        json.dumps(data, ensure_ascii=True, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
