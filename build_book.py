"""M5: Render the corpus back into a single readable Markdown volume.

Walks corpus/*.jsonl and re-lays every extracted page as prose plus tables,
in book order and then printed-page order. Nothing is rewritten -- this is a
formatting pass over records build_corpus.py already produced.

Output is LOCAL ONLY: it is a rendering of the source PDFs, so it stays
gitignored and is never published.

Usage:  python build_book.py [--book SUBSTR] [--out PATH]
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

CORPUS = Path(r"C:\GOTProject\corpus")
OUT = Path(r"C:\GOTProject\BOOKS.md")

# Reading order: core volume first, then its supplements, line by line.
# Anything unlisted falls to the end, alphabetically.
ORDER = [
    "GURPS 4e - Basic Set - Characters",
    "GURPS 4e - Basic Set - Campaigns",
    "GURPS 4e - Martial Arts",
    "GURPS 4e - Martial Arts - Technical Grappling",
    "GURPS 4e - Martial Arts - Gladiators",
    "GURPS 4e - Martial Arts - Yrth Fighting Styles",
    "GURPS 4e - Martial Arts - Fairbairn Close Combat Systems",
    "GURPS 4e - Martial Arts - Techniques Cheat Sheet",
    "GURPS 4e - Maneuvers 4e",
    "GURPS 4e - Martial Arts Errata 4e",
    "GURPS 4e Low-Tech",
    "GURPS 4e - Low-Tech Companion 1 - Philosophers and Kings",
    "GURPS 4e - Low-Tech Companion 2 - Weapons and Warriors",
    "GURPS 4e - Low-Tech Companion 3 - Daily Life And Economics",
    "GURPS 4e - Low Tech - Instant Armor",
    "GURPS 4e - Loadouts - Low-Tech Armor",
    "GURPS 4e - Thaumatology",
    "GURPS 4e - Thaumatology - Ritual Path Magic",
    "GURPS 4e - Thaumatology - Age of Gold",
    "GURPS 4e - Thaumatology - Alchemical Baroque",
    "GURPS_4e_Thaumatology_Sorcery_Protection_and_Warning_Spells",
    "GURPS 4e - Social Engineering",
    "GURPS 4e - Social Engineering - Back to School",
    "GURPS 4e - Social Engineering - Keeping in Contact",
    "GURPS 4e - Social Engineering - Pulling Rank",
]

# A first row is a header if no cell carries a number or currency figure --
# the same test that tells build_corpus.py's output from a stray data row.
DATA_CELL = re.compile(r"[0-9$]")

CHAPTER = re.compile(
    r"CHAPTER\s+(?:ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN|ELEVEN|"
    r"TWELVE|THIRTEEN|FOURTEEN|FIFTEEN|SIXTEEN|SEVENTEEN|EIGHTEEN|NINETEEN|"
    r"TWENTY)\b",
    re.I,
)


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def rows_of(text: str) -> list[list[str]]:
    return [[c.strip() for c in line.split("|")] for line in text.splitlines()]


def render_table(text: str) -> str:
    """Markdown table when the grid is regular, fenced block when it isn't.

    A third of extracted tables never captured their printed header, and many
    are ragged besides. Forcing those into pipe syntax silently drops cells,
    so they keep their original alignment inside a fence instead.
    """
    rows = [r for r in rows_of(text) if any(c for c in r)]
    if not rows:
        return ""
    width = len(rows[0])
    regular = width >= 2 and all(len(r) == width for r in rows)
    header_ish = not any(DATA_CELL.search(c) for c in rows[0] if c)

    if regular and header_ish:
        head = "| " + " | ".join(rows[0]) + " |"
        rule = "|" + "|".join(["---"] * width) + "|"
        body = [
            "| " + " | ".join(c.replace("|", r"\|") for c in r) + " |"
            for r in rows[1:]
        ]
        return "\n".join([head, rule, *body])

    return "```\n" + text.rstrip() + "\n```"


def render_page(page: int, records: list[dict]) -> list[str]:
    prose = [r for r in records if r["type"] == "prose"]
    tables = [r for r in records if r["type"] == "table"]

    out = [f"##### p. {page}", ""]
    for r in prose:
        body = r["text"].strip()
        # Chapter openers are printed as display type; give them a heading so
        # the file is navigable and the TOC has something to point at.
        m = CHAPTER.search(body[:80])
        if m and m.start() == 0:
            out += [f"#### {body[:70].strip()}...", ""]
        out += [body, ""]
    for r in tables:
        rendered = render_table(r["text"])
        if rendered:
            out += [rendered, ""]
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--book", help="restrict to books matching this substring")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    by_book: dict[str, dict[int, list[dict]]] = defaultdict(
        lambda: defaultdict(list)
    )
    for f in sorted(CORPUS.glob("*.jsonl")):
        if f.name.startswith("_"):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if args.book and args.book.lower() not in r["book"].lower():
                continue
            by_book[r["book"]][r["printed_page"]].append(r)

    if not by_book:
        print(f"no books matched {args.book!r}")
        return 1

    rank = {name: i for i, name in enumerate(ORDER)}
    books = sorted(by_book, key=lambda b: (rank.get(b, len(ORDER)), b))

    doc: list[str] = [
        "# GURPS 4e — Rendered Corpus",
        "",
        "Assembled by `build_book.py` from `corpus/*.jsonl`, which was itself",
        "extracted from the PDFs in `pdf/`. Page numbers are printed folios.",
        "Front matter was skipped at extraction, so each book starts at its",
        "first content page. Local reference copy — not for redistribution.",
        "",
        "## Contents",
        "",
    ]
    for b in books:
        pages = by_book[b]
        lo, hi = min(pages), max(pages)
        doc.append(f"- [{b}](#{slug(b)}) — pp. {lo}–{hi} ({len(pages)} pages)")
    doc.append("")

    for b in books:
        doc += ["---", "", f"# {b}", ""]
        for page in sorted(by_book[b]):
            doc += render_page(page, by_book[b][page])

    text = "\n".join(doc)
    args.out.write_text(text, encoding="utf-8")

    pages = sum(len(p) for p in by_book.values())
    print(f"wrote {args.out}")
    print(f"  {len(books)} books, {pages} pages, {len(text):,} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
