"""M4: MCP server exposing the GURPS 4e corpus, mirroring the v5-rules surface.

Four tools, each earning its place:
  search_rules  - hybrid retrieval, fused across caller-supplied rephrasings
  get_weapon    - exact stat-block lookup (search ranks prose above tables)
  get_page      - fetch a printed page, for chasing `p. B273` cross-references
  coverage      - what the corpus does and does not contain
"""
from __future__ import annotations

import json
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from mcp.server.mcpserver import MCPServer

from search import get_index, cite

CORPUS = Path(r"C:\GOTProject\corpus")
RRF_K = 60

server = MCPServer(
    name="gurps-rules",
    instructions=(
        "Rules lookup over 25 GURPS 4e books, including both Basic Set volumes. "
        "Every result carries its book and printed page; cite them. Check the "
        "book on every result and call coverage() before trusting a miss."
    ),
)


# --------------------------------------------------------------------------
# typed weapon records, parsed from reconstructed stat tables
# --------------------------------------------------------------------------
@lru_cache(maxsize=1)
def weapon_table() -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    for f in CORPUS.glob("*.jsonl"):
        for line in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["type"] != "table":
                continue
            lines = r["text"].splitlines()
            header = [c.strip() for c in lines[0].split("|")]
            if not any(c.lower() == "weapon" for c in header):
                continue
            wcol = next(i for i, c in enumerate(header) if c.lower() == "weapon")
            current: dict | None = None
            for raw in lines[1:]:
                cells = [c.strip() for c in raw.split("|")]
                if len(cells) <= wcol:
                    continue
                name = cells[wcol]
                # blank or 'or' marks an alternate attack mode for the row above
                if name and name.lower() != "or":
                    current = {
                        "book": r["book"], "printed_page": r["printed_page"],
                        "header": lines[0], "rows": [raw],
                    }
                    out[name.lower()].append(current)
                elif current is not None:
                    current["rows"].append(raw)
    return dict(out)


def _fmt_weapon(name: str, entries: list[dict]) -> str:
    blocks = []
    for e in entries:
        rows = "\n".join(e["rows"])
        blocks.append(f"{e['book']} p.{e['printed_page']}\n{e['header']}\n{rows}")
    return f"### {name}\n\n" + "\n\n".join(blocks)


# --------------------------------------------------------------------------
# tools
# --------------------------------------------------------------------------
@server.tool()
def search_rules(
    query: str,
    rephrasings: list[str] | None = None,
    limit: int = 5,
    book: str | None = None,
    kind: str | None = None,
) -> str:
    """Search the GURPS 4e corpus. Returns passages with book and page citations.

    PASS A REPHRASING FOR ANY QUESTION ASKED IN A PLAYER'S OWN WORDS. Results
    are fused across every phrasing, and retrieval here leans lexical -- a stat
    table states each fact exactly once, so it loses to chatty prose unless the
    query uses the book's own vocabulary. Name the mechanic you think applies.

    "how much damage does an axe do" -> rephrasings=["Axe sw+2 cut damage table"]
    "can I attack twice in one turn"  -> rephrasings=["All-Out Attack Double"]

    Name the mechanic, not a synonym of the question. If you have no idea which
    term applies, omit it rather than guessing -- a rephrasing about the wrong
    mechanic pushes good results down the list.

    For a specific weapon's stats prefer get_weapon(); for a page reference like
    "p. B273" prefer get_page(). Call coverage() before trusting a miss.

    Args:
        query: a natural-language question or a term to look up.
        rephrasings: one or two restatements in GURPS rules vocabulary.
        limit: how many passages to return (default 5).
        book: restrict to books whose name contains this substring.
        kind: restrict to "table" or "prose".
    """
    ix = get_index()
    phrasings = [query] + [r for r in (rephrasings or []) if r.strip()]

    fused: dict[int, float] = defaultdict(float)
    meta: dict[int, dict] = {}
    for phrase in phrasings:
        hits = ix.search(phrase, k=40)
        for rank, h in enumerate(hits, 1):
            if book and book.lower() not in h["book"].lower():
                continue
            if kind and h["type"] != kind:
                continue
            key = id_of(ix, h)
            fused[key] += 1.0 / (RRF_K + rank)
            meta[key] = h

    if not fused:
        return (
            f"No results for {query!r}"
            + (f" (book filter {book!r})" if book else "")
            + ".\nCall coverage() to check whether this corpus contains it."
        )

    top = sorted(fused, key=lambda k: -fused[k])[:limit]
    parts = [f"{len(phrasings)} phrasing(s) fused; {len(fused)} candidates.\n"]
    for key in top:
        h = meta[key]
        parts.append(f"--- {cite(h)}  ({h['type']})\n{h['text']}")
    return "\n\n".join(parts)


def id_of(ix, hit: dict) -> int:
    return hash(hit["id"])


@server.tool()
def get_weapon(name: str) -> str:
    """Look up a weapon's stat line by name. Exact, not search.

    Prefer this over search_rules for weapon stats: it reads the reconstructed
    stat-table rows directly, so there is no ranking involved and no chance of
    returning prose that merely mentions the weapon. That failure is real here
    -- a table names each weapon once while prose about it repeats the name, so
    search can rank a discussion above the table that has the numbers.

    Returns every printing found, since supplements reprint core tables and the
    same weapon legitimately appears in several books.

    Args:
        name: weapon name, e.g. "broadsword", "estoc", "dao".
    """
    table = weapon_table()
    key = name.strip().lower()
    if key in table:
        return _fmt_weapon(name, table[key])

    near = sorted(n for n in table if key in n or n in key)
    if not near:
        return (
            f"No weapon named {name!r}.\n"
            f"The corpus holds {len(table)} distinct weapon names. "
            f"Try search_rules({name!r}) for prose mentions."
        )
    if len(near) == 1:
        return _fmt_weapon(near[0], table[near[0]])
    return (
        f"No exact match for {name!r}. Did you mean:\n  "
        + "\n  ".join(near[:20])
    )


@server.tool()
def get_page(page: int, book: str = "B") -> str:
    """Fetch everything extracted from one printed page. Resolves cross-refs.

    GURPS text is dense with references like "(pp. B273, B276)" or "(p. 221)".
    This retrieves that page directly instead of searching for it.

    The "B" prefix means Basic Set, which ships as two volumes; passing book="B"
    picks the right one automatically (Characters through p.336, Campaigns from
    p.337). Page numbers are the PRINTED folio, not a PDF index.

    Args:
        page: printed page number.
        book: book-name substring; "B" (default) resolves the Basic Set split.
    """
    ix = get_index()
    want = book.strip().lower()
    if want in ("b", "basic", "basic set"):
        want = "characters" if page <= 336 else "campaigns"

    hits = [
        c for c in ix.chunks
        if c["printed_page"] == page and want in c["book"].lower()
    ]
    if not hits:
        books = sorted({c["book"] for c in ix.chunks if want in c["book"].lower()})
        if not books:
            return f"No book matching {book!r}. Call coverage() for the list."
        return f"No page {page} in {books[0]!r}."

    name = hits[0]["book"]
    tables = [h for h in hits if h["type"] == "table"]
    prose = [h for h in hits if h["type"] == "prose"]
    out = [f"# {name} p.{page}"]
    for h in tables:
        out.append(h["text"])
    for h in prose:
        out.append(h["text"])
    return "\n\n".join(out)


@server.tool()
def coverage() -> str:
    """What this corpus does and does not contain. Call before trusting a miss.

    A search always returns its nearest matches, so an unanswerable question
    produces confident-looking output. This tool is how to tell the difference.
    """
    # Ranges come from the pages actually extracted, not from the page-offset
    # arithmetic -- front matter is skipped, so computed bounds overshoot.
    seen: dict[str, list[int]] = defaultdict(list)
    for c in get_index().chunks:
        if c["printed_page"] is not None:
            seen[c["book"]].append(c["printed_page"])

    lines = [
        f"{len(seen)} GURPS 4e books indexed. Page numbers are printed folios.",
        "",
    ]
    for name in sorted(seen):
        pages = seen[name]
        lines.append(
            f"  {name[:56]:<56} pp.{min(pages)}-{max(pages)} "
            f"({len(set(pages))} pages)"
        )
    lines += [
        "",
        "INCLUDED: both Basic Set volumes (Characters, Campaigns), Martial Arts,",
        "Low-Tech, Thaumatology, Social Engineering and their supplements.",
        "",
        "NOT INCLUDED: the rest of GURPS 4e -- Magic, Powers, Ultra-Tech,",
        "High-Tech, Bio-Tech, Space, Fantasy, Horror, Traveller and every other",
        "line. Questions about those still return results here, drawn from the",
        "books above, so check the `book` field on every result before citing.",
        "",
        "KNOWN LIMITS: stat tables are reconstructed from PDF geometry rather",
        "than tagged markup; a table whose header was never printed on the page",
        "may have imperfect column alignment. Retrieval measures hit@5 0.83 on a",
        "30-question set, so a miss is possible on content that IS present --",
        "retry via get_weapon() or get_page() before concluding it is absent.",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    server.run(transport="stdio")
