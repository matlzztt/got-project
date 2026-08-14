"""M3: chunk the corpus, embed it, and persist a hybrid-searchable index.

Prose is split on sentence boundaries with overlap; tables are kept atomic
and always carry their header row, re-emitted per chunk when a table has to
be split. Stat rows are terse and embed poorly, so BM25 does the heavy
lifting for exact terms -- see search.py.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

import numpy as np
from fastembed import TextEmbedding

CORPUS = Path(r"C:\GOTProject\corpus")
INDEX = Path(r"C:\GOTProject\index")
MODEL = "BAAI/bge-small-en-v1.5"

MAX_CHARS = 1600      # ~400 tokens, safely under the model's 512 limit
OVERLAP = 240
MIN_CHARS = 120

# Tables are chunked far smaller than prose on purpose. A stat table states
# each fact exactly once, so a weapon buried in a 25-row chunk is swamped by
# its neighbours under BM25, while chatty prose repeating the same name wins.
# Narrow row-groups keep the matched row's term density competitive.
TABLE_MAX_CHARS = 450

SENT = re.compile(r"(?<=[.!?])\s+")


def chunk_prose(text: str) -> list[str]:
    sents, chunks, cur = SENT.split(text), [], ""
    for s in sents:
        if len(cur) + len(s) + 1 <= MAX_CHARS:
            cur = f"{cur} {s}".strip()
            continue
        if cur:
            chunks.append(cur)
        # carry a tail of the previous chunk for context continuity
        tail = cur[-OVERLAP:] if cur else ""
        cur = f"{tail} {s}".strip() if tail else s
        while len(cur) > MAX_CHARS:          # a single monster sentence
            chunks.append(cur[:MAX_CHARS])
            cur = cur[MAX_CHARS - OVERLAP:]
    if cur:
        chunks.append(cur)
    return [c for c in chunks if len(c) >= MIN_CHARS]


def chunk_table(text: str) -> list[str]:
    lines = text.splitlines()
    if not lines:
        return []
    header, rows = lines[0], lines[1:]
    if not rows:
        return [header]
    out, cur = [], []
    for r in rows:
        candidate = "\n".join([header] + cur + [r])
        if cur and len(candidate) > TABLE_MAX_CHARS:
            out.append("\n".join([header] + cur))
            cur = [r]
        else:
            cur.append(r)
    if cur:
        out.append("\n".join([header] + cur))
    return out


def sha(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def load_cache() -> dict[str, np.ndarray]:
    """Map sha(embed-text) -> vector, recovered from the previous index."""
    chunks_f, vecs_f = INDEX / "chunks.jsonl", INDEX / "embeddings.npy"
    if not (chunks_f.exists() and vecs_f.exists()):
        return {}
    old = [json.loads(l) for l in chunks_f.read_text(encoding="utf-8").splitlines()]
    vecs = np.load(vecs_f)
    if len(old) != len(vecs):
        return {}
    return {
        sha(f"{c['book']} p.{c['printed_page']}\n{c['text']}"): vecs[i]
        for i, c in enumerate(old)
    }


def main() -> int:
    INDEX.mkdir(exist_ok=True)
    chunks: list[dict] = []

    for f in sorted(CORPUS.glob("*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            parts = (chunk_table(r["text"]) if r["type"] == "table"
                     else chunk_prose(r["text"]))
            for n, part in enumerate(parts):
                chunks.append({
                    "id": f"{r['id']}#c{n}",
                    "book": r["book"],
                    "printed_page": r["printed_page"],
                    "type": r["type"],
                    "text": part,
                })

    print(f"chunks: {len(chunks)}")
    by_type: dict[str, int] = {}
    for c in chunks:
        by_type[c["type"]] = by_type.get(c["type"], 0) + 1
    print(f"  by type: {by_type}")
    lens = [len(c["text"]) for c in chunks]
    print(f"  chars: mean={sum(lens) // len(lens)} max={max(lens)}")

    # prefix recommended by BGE for passage-side embeddings
    texts = [f"{c['book']} p.{c['printed_page']}\n{c['text']}" for c in chunks]

    # Reuse vectors for unchanged text -- a full re-embed costs ~25 min on CPU,
    # and most re-runs only touch one slice of the corpus.
    cache = load_cache()
    todo = [i for i, t in enumerate(texts) if sha(t) not in cache]
    print(f"embedding with {MODEL}: {len(todo)} new, {len(texts) - len(todo)} cached")

    if todo:
        model = TextEmbedding(MODEL)
        fresh = list(model.embed([texts[i] for i in todo], batch_size=64))
        for i, v in zip(todo, fresh):
            cache[sha(texts[i])] = np.asarray(v, dtype=np.float32)

    vecs = np.stack([cache[sha(t)] for t in texts]).astype(np.float32)
    vecs /= np.linalg.norm(vecs, axis=1, keepdims=True) + 1e-9
    print(f"  embeddings: {vecs.shape}")

    np.save(INDEX / "embeddings.npy", vecs)
    with (INDEX / "chunks.jsonl").open("w", encoding="utf-8") as fh:
        for c in chunks:
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"wrote {INDEX}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
