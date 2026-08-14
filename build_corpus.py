"""M2: Build a structured GURPS 4e corpus from PDFs.

Emits JSONL records carrying book + printed-page provenance, with prose
de-hyphenated and borderless stat tables reconstructed via column anchoring.

Usage:  python build_corpus.py [--book SUBSTR] [--limit N]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pymupdf

PDF_DIR = Path(r"C:\GOTProject\pdf")
OUT_DIR = Path(r"C:\GOTProject\corpus")

COL_GAP = 12.0        # pt gap between words that suggests a column break
ANCHOR_TOL = 6.0      # pt tolerance when clustering x0 into columns
MIN_TABLE_LINES = 4   # consecutive table-ish lines needed to call it a table
LINE_TOL = 3.0        # pt tolerance when grouping words into a line
GUTTER_TOL = 2.0      # pt slack when deciding a block spans the column gutter


# --------------------------------------------------------------------------
# page geometry helpers
# --------------------------------------------------------------------------
def page_lines(page) -> list[list[dict]]:
    """Group a page's words into visual lines, left-to-right."""
    words = [
        {"x0": w[0], "y0": w[1], "x1": w[2], "text": w[4]}
        for w in page.get_text("words")
    ]
    buckets: dict[float, list[dict]] = {}
    for w in words:
        buckets.setdefault(round(w["y0"] / LINE_TOL) * LINE_TOL, []).append(w)
    return [sorted(buckets[k], key=lambda w: w["x0"]) for k in sorted(buckets)]


def page_zones(page) -> list[list[tuple]]:
    """Text blocks grouped into reading-order zones.

    A block spanning the gutter (headings, full-width stat tables) is its own
    zone; consecutive column blocks form a band read left column first, then
    right. Without this, y-grouping reads straight across the gutter and
    interleaves the two columns.
    """
    g = page.rect.width / 2
    blocks = sorted((b for b in page.get_text("blocks") if b[6] == 0),
                    key=lambda b: b[1])
    zones: list[list[tuple]] = []
    band: list[tuple[tuple, str]] = []
    full: list[tuple] = []

    def flush_band() -> None:
        for side in ("left", "right"):
            side_blocks = [b for b, k in band if k == side]
            if side_blocks:
                zones.append(side_blocks)
        band.clear()

    def flush_full() -> None:
        # consecutive full-width blocks belong together: a stat table's header
        # row and its data rows are separate blocks but one logical table
        if full:
            zones.append(list(full))
            full.clear()

    for b in blocks:
        x0, x1 = b[0], b[2]
        if x0 < g - GUTTER_TOL and x1 > g + GUTTER_TOL:
            flush_band()
            full.append(b)
        else:
            flush_full()
            band.append((b, "left" if x1 <= g + GUTTER_TOL else "right"))
    flush_band()
    flush_full()
    return zones


def lines_in(words: list[dict], blocks: list[tuple]) -> list[list[dict]]:
    """Group the words falling inside these blocks into visual lines."""
    boxes = [(b[0], b[1], b[2], b[3]) for b in blocks]
    buckets: dict[float, list[dict]] = {}
    for w in words:
        cx, cy = (w["x0"] + w["x1"]) / 2, w["y0"] + 1
        if any(a <= cx <= c and b <= cy <= d + 2 for a, b, c, d in boxes):
            buckets.setdefault(round(w["y0"] / LINE_TOL) * LINE_TOL, []).append(w)
    return [sorted(buckets[k], key=lambda w: w["x0"]) for k in sorted(buckets)]


def _offset_votes(doc, outer_only: bool) -> Counter[int]:
    """Vote on printed-minus-index using digits in the header/footer band.

    Page numbers sit in the outer margin and share their line with a running
    header, so line isolation is not a usable signal -- position is.
    """
    votes: Counter[int] = Counter()
    for i, page in enumerate(doc):
        h, wd = page.rect.height, page.rect.width
        for x0, y0, x1, _y1, text, *_ in page.get_text("words"):
            if not (text.isdigit() and len(text) <= 4):
                continue
            if not (y0 < h * 0.07 or y0 > h * 0.93):
                continue
            if outer_only and not (x0 < wd * 0.15 or x1 > wd * 0.85):
                continue
            votes[int(text) - i] += 1
    return votes


def detect_page_offset(doc) -> int | None:
    """Infer printed_page = pdf_index + offset; outer-margin first, then band."""
    need = max(5, doc.page_count * 0.15)
    for outer_only in (True, False):
        votes = _offset_votes(doc, outer_only)
        if votes:
            offset, hits = votes.most_common(1)[0]
            if hits >= need:
                return offset
    # single-sheet handouts carry no folio; treat as page 1..n
    return 1 if doc.page_count <= 2 else None


# --------------------------------------------------------------------------
# table detection + reconstruction
# --------------------------------------------------------------------------
def is_tableish(line: list[dict]) -> bool:
    if len(line) < 3:
        return False
    gaps = sum(
        1 for a, b in zip(line, line[1:]) if b["x0"] - a["x1"] > COL_GAP
    )
    return gaps >= 2


def table_regions(lines: list[list[dict]]) -> list[tuple[int, int]]:
    """Return (start, end) index runs of consecutive table-ish lines."""
    regions, run = [], 0
    for i, line in enumerate(lines):
        if is_tableish(line):
            run += 1
        else:
            if run >= MIN_TABLE_LINES:
                regions.append((i - run, i))
            run = 0
    if run >= MIN_TABLE_LINES:
        regions.append((len(lines) - run, len(lines)))
    return regions


def column_anchors(region: list[list[dict]]) -> list[float]:
    """Cluster word x0 positions into column anchors by frequency."""
    clusters: list[list[float]] = []
    for x in sorted(w["x0"] for line in region for w in line):
        if clusters and x - clusters[-1][-1] <= ANCHOR_TOL:
            clusters[-1].append(x)
        else:
            clusters.append([x])
    need = max(2, len(region) * 0.35)
    return [sum(c) / len(c) for c in clusters if len(c) >= need]


def _alpha_ratio(line: list[dict]) -> float:
    chars = "".join(w["text"] for w in line)
    return sum(c.isalpha() for c in chars) / max(1, len(chars))


def is_header_like(line: list[dict]) -> bool:
    """A column-header row, as opposed to a row of textual data.

    Alphabetic-ratio alone is not enough: rows like
    'Reverse Grip | A | Any MWS | PS-6, -4, or -0' read as mostly letters and
    were being mistaken for headers, shattering text-heavy tables. Real
    headers ('TL Weapon Damage Reach Parry') carry no digits at all.
    """
    if not is_header_cand(line):
        return False
    if any(any(ch.isdigit() for ch in w["text"]) for w in line):
        return False
    return _alpha_ratio(line) >= 0.8


def is_header_cand(line: list[dict]) -> bool:
    """Loose test: might this row be a header?

    Used only to nominate candidates, which anchor_penalty then ranks by fit,
    so a false positive here is harmless. Splitting a region is not forgiving
    that way, which is why is_header_like stays strict.
    """
    return len(line) >= 3 and is_tableish(line) and _alpha_ratio(line) >= 0.7


def split_at_headers(lines: list[list[dict]], s: int, e: int) -> list[tuple[int, int]]:
    """Cut a table region wherever a fresh header row appears inside it.

    Pages often stack two stat tables back to back with no blank line between
    them. Left merged, the second table's header sits mid-region, so anchors
    fall back to clustering and every row over-segments.
    """
    cuts = [s] + [j for j in range(s + 1, e) if is_header_like(lines[j])] + [e]
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a >= 2]


def find_header(lines: list[list[dict]], start: int, look: int = 5) -> int | None:
    """Locate the column-header row just above a table region.

    Style rubrics ('BROADSWORD') and parry lines break the run of table-ish
    lines, so the header is usually stranded a few lines above the data.
    """
    for j in range(start - 1, max(-1, start - look - 1), -1):
        if is_header_cand(lines[j]):
            return j
    return None


def header_anchors(region: list[list[dict]]) -> list[float]:
    """Prefer the header row's x positions -- clustering over-segments cells
    like 'sw+2 cut' whose two tokens sit at stable but distinct x."""
    head = region[0]
    if len(head) >= 3 and _alpha_ratio(head) >= 0.75:
        return [w["x0"] for w in head]
    return []


def make_bounds(anchors: list[float]) -> list[tuple[float, float]]:
    bounds = []
    for i, a in enumerate(anchors):
        lo = 0.0 if i == 0 else (anchors[i - 1] + a) / 2
        hi = 1e6 if i == len(anchors) - 1 else (anchors[i + 1] + a) / 2
        bounds.append((lo, hi))
    return bounds


def assign(line: list[dict], bounds: list[tuple[float, float]]) -> list[list[dict]]:
    cells: list[list[dict]] = [[] for _ in bounds]
    for w in line:
        for i, (lo, hi) in enumerate(bounds):
            if lo <= w["x0"] < hi:
                cells[i].append(w)
                break
    return cells


def anchor_penalty(body: list[list[dict]], anchors: list[float]) -> float:
    """How badly do these column anchors fit these rows?

    A header borrowed from the wrong table lands two real columns in one cell,
    leaving a visible gap inside it and an empty column beside it. Both are
    counted here so the best-fitting header can be chosen rather than assumed.
    """
    if len(anchors) < 2:
        return 1e9
    bounds = make_bounds(anchors)
    merged = split = 0
    filled: set[int] = set()
    for line in body:
        cells = assign(line, bounds)
        prev: list[dict] | None = None
        for i, cell in enumerate(cells):
            if not cell:
                continue
            filled.add(i)
            # two real columns crammed into one cell: a wide gap inside it
            for a, b in zip(cell, cell[1:]):
                if b["x0"] - a["x1"] > COL_GAP:
                    merged += 1
            # one phrase torn across two cells: no gap at the boundary.
            # Without this, per-word clustering always wins -- it never
            # merges anything -- and wrapped cells like "chest, upper legs
            # (front)" get shredded into four columns.
            if prev is not None and cell[0]["x0"] - prev[-1]["x1"] < COL_GAP:
                split += 1
            prev = cell
    return 2.0 * merged + 2.0 * split + (len(bounds) - len(filled))


def reconstruct(region: list[list[dict]], anchors: list[float]) -> list[list[str]]:
    if len(anchors) < 2:
        return []
    bounds = make_bounds(anchors)
    return [
        [" ".join(w["text"] for w in cell) for cell in assign(line, bounds)]
        for line in region
    ]


# --------------------------------------------------------------------------
# text cleaning
# --------------------------------------------------------------------------
DITTO = "\ufffd"


def clean_prose(text: str) -> str:
    # join hyphenated line breaks: lowercase continuation drops the hyphen
    text = re.sub(r"(\w)-\n([a-z])", r"\1\2", text)
    text = re.sub(r"(\w)-\n([A-Z])", r"\1-\2", text)
    text = text.replace("\n", " ")
    text = re.sub(r"[ \t]{2,}", " ", text)          # justified-text padding
    text = text.replace(DITTO, "")
    return text.strip()


def render_table(rows: list[list[str]]) -> str:
    keep = [r for r in rows if any(c.strip() for c in r)]
    if not keep:
        return ""
    out = []
    for r in keep:
        cells = [c.replace(DITTO, "〃").strip() for c in r]
        out.append(" | ".join(cells))
    return "\n".join(out)


DOTTED = re.compile(r"\.\s?\.\s?\.\s?\.")


def is_front_matter(lines: list[list[dict]]) -> bool:
    if not lines:
        return True
    texts = [" ".join(w["text"] for w in l) for l in lines]
    dotted = sum(1 for t in texts if DOTTED.search(t))
    return dotted >= max(4, len(texts) * 0.25)


# --------------------------------------------------------------------------
# per-book extraction
# --------------------------------------------------------------------------
def slug(name: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-").lower()
    return re.sub(r"-+", "-", s)


def extract_book(path: Path) -> tuple[list[dict], dict]:
    doc = pymupdf.open(path)
    book = path.stem.strip()
    offset = detect_page_offset(doc)
    records: list[dict] = []
    stats = {
        "book": book,
        "pdf_pages": doc.page_count,
        "page_offset": offset,
        "prose": 0,
        "tables": 0,
        "skipped_front_matter": 0,
        "inherited_headers": 0,
    }
    last_header: tuple[int, list[dict]] | None = None

    for i, page in enumerate(doc):
        lines = page_lines(page)
        if is_front_matter(lines):
            stats["skipped_front_matter"] += 1
            continue
        printed = i + offset if offset is not None else None
        words = [
            {"x0": w[0], "y0": w[1], "x1": w[2], "text": w[4]}
            for w in page.get_text("words")
        ]
        # a stat table and its header often land in different zones
        page_heads = [l for l in lines if is_header_cand(l)]
        prose_lines: list[str] = []

        for zi, zblocks in enumerate(page_zones(page)):
            zlines = lines_in(words, zblocks)
            if not zlines:
                continue
            regions = table_regions(zlines)
            covered = {n for s, e in regions for n in range(s, e)}

            for rs, re_ in regions:
              for s, e in split_at_headers(zlines, rs, re_):
                if is_header_like(zlines[s]):
                    head, body = zlines[s], zlines[s + 1:e]
                else:
                    head, body = None, zlines[s:e]
                    hj = find_header(zlines, s)
                    if hj is not None:
                        covered.add(hj)
                        head = zlines[hj]

                # Rank every plausible header by how well it actually fits
                # these rows. A table can sit in a different zone from its own
                # header, and an inherited one from another page may have
                # columns at different x -- silently merging two of them.
                cands: list[tuple[float, list[dict] | None, list[float]]] = []
                for cand in [head, *page_heads, last_header[1] if last_header else None]:
                    if cand is None:
                        continue
                    anc = [w["x0"] for w in cand]
                    cands.append((anchor_penalty(body, anc), cand, anc))
                clustered = column_anchors(body)
                if clustered:
                    cands.append((anchor_penalty(body, clustered) + 1.0, None, clustered))

                if not cands:
                    continue
                _, head, anchors = min(cands, key=lambda c: c[0])
                if head is not None:
                    last_header = (i, head)

                region = ([head] if head else []) + body
                rows = reconstruct(region, anchors)
                text = render_table(rows)
                if len(text) < 40:
                    continue
                records.append({
                    "id": f"{slug(book)}#p{printed}#t{zi}.{s}",
                    "book": book,
                    "printed_page": printed,
                    "pdf_page": i,
                    "type": "table",
                    "rows": len(rows),
                    "cols": len(rows[0]) if rows else 0,
                    "text": text,
                })
                stats["tables"] += 1

            prose_lines.extend(
                " ".join(w["text"] for w in l)
                for n, l in enumerate(zlines) if n not in covered
            )

        prose = clean_prose("\n".join(prose_lines))
        if len(prose) >= 80:
            records.append({
                "id": f"{slug(book)}#p{printed}#prose",
                "book": book,
                "printed_page": printed,
                "pdf_page": i,
                "type": "prose",
                "text": prose,
            })
            stats["prose"] += 1

    doc.close()
    return records, stats


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--book", help="only books whose name contains this")
    ap.add_argument("--limit", type=int, help="stop after N books")
    args = ap.parse_args()

    OUT_DIR.mkdir(exist_ok=True)
    pdfs = sorted(PDF_DIR.glob("*.pdf"))
    if args.book:
        pdfs = [p for p in pdfs if args.book.lower() in p.stem.lower()]
    if args.limit:
        pdfs = pdfs[: args.limit]

    all_stats, total = [], 0
    for p in pdfs:
        try:
            records, stats = extract_book(p)
        except Exception as exc:  # keep going; report at the end
            print(f"  !! FAILED {p.stem}: {exc}", file=sys.stderr)
            all_stats.append({"book": p.stem, "error": str(exc)})
            continue
        out = OUT_DIR / f"{slug(p.stem)}.jsonl"
        with out.open("w", encoding="utf-8") as fh:
            for r in records:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        total += len(records)
        all_stats.append(stats)
        off = stats["page_offset"]
        print(
            f"  {p.stem[:52]:<52} "
            f"pages={stats['pdf_pages']:>4} off={str(off):>4} "
            f"prose={stats['prose']:>4} tables={stats['tables']:>4}"
        )

    (OUT_DIR / "_stats.json").write_text(
        json.dumps(all_stats, indent=2), encoding="utf-8"
    )
    ok = [s for s in all_stats if "error" not in s]
    print(f"\nbooks={len(ok)}/{len(all_stats)}  records={total}")
    print(f"no page offset: {[s['book'] for s in ok if s['page_offset'] is None]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
