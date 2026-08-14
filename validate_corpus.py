"""M2 validation: page provenance, table fidelity, prose cleanliness."""
import json
import re
from pathlib import Path

import pymupdf

PDF_DIR = Path(r"C:\GOTProject\pdf")
OUT_DIR = Path(r"C:\GOTProject\corpus")
stats = {s["book"]: s for s in json.loads((OUT_DIR / "_stats.json").read_text())}

print("=" * 78)
print("1. PAGE PROVENANCE  (does index+offset match the printed folio?)")
print("=" * 78)
total_ok = total_chk = 0
for pdf in sorted(PDF_DIR.glob("*.pdf")):
    st = stats.get(pdf.stem.strip())
    if not st or st.get("page_offset") is None:
        continue
    off = st["page_offset"]
    doc = pymupdf.open(pdf)
    ok = chk = 0
    for i in range(0, doc.page_count, max(1, doc.page_count // 12)):
        page = doc[i]
        h, wd = page.rect.height, page.rect.width
        folios = [
            int(t) for x0, y0, x1, _y1, t, *_ in page.get_text("words")
            if t.isdigit() and len(t) <= 4
            and (y0 < h * 0.07 or y0 > h * 0.93)
            and (x0 < wd * 0.15 or x1 > wd * 0.85)
        ]
        if not folios:
            continue
        chk += 1
        ok += (i + off) in folios
    doc.close()
    total_ok += ok
    total_chk += chk
    if chk:
        flag = "OK " if ok == chk else "BAD"
        print(f"  {flag} {pdf.stem[:50]:<50} {ok}/{chk} sampled pages")
print(f"\n  TOTAL: {total_ok}/{total_chk} sampled pages agree")

print("\n" + "=" * 78)
print("2. TABLE FIDELITY  (Melee Weapon Table, Martial Arts)")
print("=" * 78)
recs = [
    json.loads(l)
    for l in (OUT_DIR / "gurps-4e-martial-arts.jsonl").read_text(encoding="utf-8").splitlines()
]
hits = [r for r in recs if r["type"] == "table" and "Estoc" in r["text"]]
print(f"  table records containing 'Estoc': {len(hits)}")
for r in hits[:1]:
    print(f"  id={r['id']}  printed_page={r['printed_page']}  {r['rows']}x{r['cols']}")
    for line in r["text"].splitlines()[:8]:
        print("    " + line[:92])
    checks = {
        "Dao row":   "Dao" in r["text"] and "sw+2 cut" in r["text"] and "$700" in r["text"],
        "Estoc row": "Estoc" in r["text"] and "thr+2 imp" in r["text"] and "$500" in r["text"],
        "Jo row":    "Jo" in r["text"] and "$10" in r["text"],
    }
    for k, v in checks.items():
        print(f"    {'PASS' if v else 'FAIL'}  {k}")

print("\n" + "=" * 78)
print("3. PROSE CLEANLINESS")
print("=" * 78)
allrecs, hyph, dbl = [], 0, 0
for f in OUT_DIR.glob("*.jsonl"):
    for line in f.read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        allrecs.append(r)
        if r["type"] == "prose":
            hyph += len(re.findall(r"\w-\s\w", r["text"]))
            dbl += len(re.findall(r"  +", r["text"]))
prose = [r for r in allrecs if r["type"] == "prose"]
tables = [r for r in allrecs if r["type"] == "table"]
chars = sum(len(r["text"]) for r in allrecs)
print(f"  records: {len(allrecs)}  (prose {len(prose)}, table {len(tables)})")
print(f"  total chars: {chars:,}  (~{chars // 4:,} tokens)")
print(f"  residual mid-word hyphen breaks: {hyph}")
print(f"  residual double-spaces: {dbl}")
print(f"  records missing printed_page: {sum(1 for r in allrecs if r['printed_page'] is None)}")

sample = next(r for r in prose if r["book"].endswith("Martial Arts") and len(r["text"]) > 600)
print(f"\n  SAMPLE prose  {sample['book']} p.{sample['printed_page']}")
print("  " + sample["text"][:420].replace("\n", " "))
