"""M3: hybrid retrieval over the GURPS index.

Dense embeddings handle paraphrase ("how do I trip someone?"); BM25 handles
the exact proper nouns and stat tokens GURPS is dense with ("Estoc", "sw+2",
"B273"). Neither alone is sufficient -- stat rows embed poorly, and prose
questions rarely share surface tokens with the rule that answers them.
"""
from __future__ import annotations

import json
import math
import os
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

import numpy as np

INDEX = Path(r"C:\GOTProject\index")
MODEL = "BAAI/bge-small-en-v1.5"

K1, B = 1.5, 0.75

# Weight on dense; (1-ALPHA) on BM25. Tuned on eval.py's 30 known-answer
# cases: 0.2 matches pure BM25 (hit@1 0.70, MRR 0.746) while keeping a
# semantic fallback for paraphrases with no lexical overlap. Pushing dense
# higher collapses stat lookups -- 0.31 hit@5 at ALPHA=1.0 -- because a stat
# table states each fact once and embeds poorly.
ALPHA = 0.2

# keep GURPS-shaped tokens intact: sw+2, thr-1, $500, b273, 0u
TOKEN = re.compile(r"[a-z0-9][a-z0-9+'\-]*|\$\d[\d,]*")


def tokenize(text: str) -> list[str]:
    return TOKEN.findall(text.lower())


class Index:
    def __init__(self) -> None:
        self.chunks = [
            json.loads(l)
            for l in (INDEX / "chunks.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        self.vecs = np.load(INDEX / "embeddings.npy")
        docs = [tokenize(c["text"]) for c in self.chunks]
        self.tf = [Counter(d) for d in docs]
        self.dl = np.array([len(d) for d in docs], dtype=np.float32)
        self.avgdl = float(self.dl.mean())
        df: Counter[str] = Counter()
        for d in docs:
            df.update(set(d))
        n = len(docs)
        self.idf = {
            t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()
        }
        self.postings: dict[str, list[int]] = {}
        for i, d in enumerate(docs):
            for t in set(d):
                self.postings.setdefault(t, []).append(i)

    def bm25(self, query: str) -> np.ndarray:
        scores = np.zeros(len(self.chunks), dtype=np.float32)
        for term in tokenize(query):
            idf = self.idf.get(term)
            if idf is None:
                continue
            for i in self.postings[term]:
                f = self.tf[i][term]
                denom = f + K1 * (1 - B + B * self.dl[i] / self.avgdl)
                scores[i] += idf * (f * (K1 + 1)) / denom
        return scores

    def dense(self, query: str) -> np.ndarray:
        q = _embed(f"Represent this sentence for searching relevant passages: {query}")
        return self.vecs @ q

    def search(self, query: str, k: int = 5, alpha: float = ALPHA) -> list[dict]:
        d, s = self.dense(query), self.bm25(query)
        hits = []
        for name, arr in (("dense", d), ("bm25", s)):
            lo, hi = float(arr.min()), float(arr.max())
            hits.append((arr - lo) / (hi - lo) if hi > lo else arr * 0)
        combined = alpha * hits[0] + (1 - alpha) * hits[1]
        order = np.argsort(-combined)[:k]
        out = []
        for i in order:
            c = dict(self.chunks[i])
            c["score"] = float(combined[i])
            c["dense"] = float(d[i])
            c["bm25"] = float(s[i])
            out.append(c)
        return out


@lru_cache(maxsize=1)
def _model():
    from fastembed import TextEmbedding
    return TextEmbedding(MODEL)


def _embed(text: str) -> np.ndarray:
    v = np.array(list(_model().embed([text]))[0], dtype=np.float32)
    return v / (np.linalg.norm(v) + 1e-9)


@lru_cache(maxsize=1)
def get_index() -> Index:
    return Index()


def cite(c: dict) -> str:
    return f"{c['book']} p.{c['printed_page']}"


def main() -> int:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="+")
    ap.add_argument("-k", type=int, default=5)
    ap.add_argument("--alpha", type=float, default=ALPHA)
    args = ap.parse_args()

    ix = get_index()
    for r in ix.search(" ".join(args.query), args.k, args.alpha):
        print(f"\n[{r['score']:.3f}  dense={r['dense']:.3f} bm25={r['bm25']:.1f}]"
              f"  {cite(r)}  ({r['type']})")
        for line in r["text"].splitlines()[:6]:
            print("   " + line[:100])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
