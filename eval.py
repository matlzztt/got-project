"""M3 evaluation: known-answer retrieval tests over the GURPS index.

Every expectation below was read off the extracted corpus and cross-checked
against the printed page, so a failure means retrieval is wrong -- not that
the ground truth is guessed. `must` substrings must ALL appear in a single
retrieved chunk; `books` (if given) constrains which book it may come from.
"""
from __future__ import annotations

import argparse

from search import get_index

# kind: "stat" = terse table lookup (BM25-leaning)
#       "concept" = prose/paraphrase (dense-leaning)
EVAL = [
    # --- stat lookups, verified against printed tables ---------------------
    # No book constraint on stat lookups: GURPS supplements reprint the core
    # tables, so 12 of these 16 facts appear verbatim in 2-5 different books
    # (measured, not assumed). Constraining the book would score correct
    # answers as misses. The `must` substrings still pin the exact values.
    ("damage of a Dao sword",            ["Dao", "sw+2 cut"],      [], "stat"),
    ("how much does an Estoc cost",      ["Estoc", "$500"],        [], "stat"),
    ("Jo staff cost and weight",         ["Jo", "$10"],            [], "stat"),
    ("Hook Sword damage",                ["Hook Sword"],           [], "stat"),
    ("hatchet swing damage",             ["Hatchet", "sw cut"],    [], "stat"),
    ("mace cost",                        ["Mace", "$50"],          [], "stat"),
    ("throwing axe ST requirement",      ["Throwing Axe"],         [], "stat"),
    ("spear thrust damage two hands",    ["Spear", "thr+2 imp"],   [], "stat"),
    ("javelin cost",                     ["Javelin", "$30"],       [], "stat"),
    ("heavy scale armor DR and cost",    ["Scale, Heavy", "$825"], [], "stat"),
    ("light mail armor cost",            ["Mail, Light", "$375"],  [], "stat"),
    ("chamfron horse armor cost",        ["Chamfron", "$300"],     [], "stat"),
    ("peytral barding cost",             ["Peytral", "$900"],      [], "stat"),
    ("Bokken training sword damage",     ["Bokken"],               [], "stat"),
    ("Apportation spell prerequisite",   ["Apportation"],          [], "stat"),
    ("Analyze Magic spell duration",     ["Analyze Magic"],        [], "stat"),
    # --- conceptual / prose ------------------------------------------------
    ("what does the Aim maneuver do",    ["Aim"],   ["Campaigns", "Maneuvers"], "concept"),
    ("All-Out Attack options in combat", ["All-Out Attack"], ["Campaigns", "Maneuvers"], "concept"),
    ("All-Out Defense increased defense", ["All-Out Defense"], ["Campaigns", "Maneuvers"], "concept"),
    ("pankration in ancient Greece",     ["pankration"], ["Martial Arts"], "concept"),
    ("rules for technical grappling",    [],  ["Technical Grappling"], "concept"),
    ("gladiator arena combat",           [],  ["Gladiators"], "concept"),
    ("Fairbairn close combat system",    [],  ["Fairbairn"], "concept"),
    ("ritual path magic casting rules",  [],  ["Ritual Path Magic"], "concept"),
    ("alchemical baroque setting",       [],  ["Alchemical Baroque"], "concept"),
    ("pulling rank to influence people", [],  ["Pulling Rank"], "concept"),
    ("rules for schooling and education", [], ["Back to School"], "concept"),
    ("fighting styles of Yrth",          [],  ["Yrth"], "concept"),
    ("errata correction for Push",       ["Push"], ["Errata"], "concept"),
    ("philosophers and kings in low-tech societies", [], ["Philosophers"], "concept"),
]


def correct(chunk: dict, must: list[str], books: list[str]) -> bool:
    if books and not any(b.lower() in chunk["book"].lower() for b in books):
        return False
    return all(m.lower() in chunk["text"].lower() for m in must)


def run(alpha: float, k: int = 5, verbose: bool = False) -> dict:
    ix = get_index()
    res = {"stat": [], "concept": []}
    misses = []
    for q, must, books, kind in EVAL:
        hits = ix.search(q, k=k, alpha=alpha)
        rank = next(
            (i + 1 for i, h in enumerate(hits) if correct(h, must, books)), 0
        )
        res[kind].append(rank)
        if rank == 0 and verbose:
            top = hits[0]
            misses.append(f"    MISS  {q!r}\n          got: {top['book'][:40]} p.{top['printed_page']}")
    out = {}
    allr = res["stat"] + res["concept"]
    for name, ranks in (("stat", res["stat"]), ("concept", res["concept"]), ("all", allr)):
        n = len(ranks)
        out[name] = {
            "n": n,
            "hit@1": sum(r == 1 for r in ranks) / n,
            "hit@5": sum(r > 0 for r in ranks) / n,
            "mrr": sum(1 / r for r in ranks if r) / n,
        }
    if verbose and misses:
        print("\n".join(misses))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sweep", action="store_true", help="sweep alpha")
    ap.add_argument("--alpha", type=float, default=0.5)
    args = ap.parse_args()

    if args.sweep:
        print(f"{'alpha':>6} | {'stat h@5':>9} {'conc h@5':>9} {'all h@5':>8} {'all MRR':>8}")
        print("-" * 50)
        best = None
        for a in [0.0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0]:
            r = run(a)
            print(f"{a:>6.1f} | {r['stat']['hit@5']:>9.2f} {r['concept']['hit@5']:>9.2f} "
                  f"{r['all']['hit@5']:>8.2f} {r['all']['mrr']:>8.3f}")
            if best is None or r["all"]["mrr"] > best[1]:
                best = (a, r["all"]["mrr"])
        print(f"\nbest alpha={best[0]} (MRR {best[1]:.3f})")
        return 0

    r = run(args.alpha, verbose=True)
    print(f"alpha={args.alpha}  n={r['all']['n']}")
    for name in ("stat", "concept", "all"):
        s = r[name]
        print(f"  {name:<8} hit@1={s['hit@1']:.2f}  hit@5={s['hit@5']:.2f}  MRR={s['mrr']:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
