# DATABASE.md — the `gurps-rules` corpus

Context card for any Claude instance connected to the `gurps-rules` MCP server.
Read this before answering a GURPS question: it tells you what is in the index,
what is *not*, which tool answers which question, and how retrieval fails here.

Everything below was measured against `index/chunks.jsonl` and `corpus/*.jsonl`
on 2026-08-15, not recalled from the books.

---

## 1. Thirty-second version

- **25 GURPS 4th Edition books**, 8,424 chunks, 1,946 printed pages.
- Line coverage is **Basic Set + Martial Arts + Low-Tech + Thaumatology +
  Social Engineering**, each with its supplements. Nothing else.
- **`GURPS Magic` is not here.** Neither is Powers, Ultra-Tech, High-Tech,
  Fantasy, Horror, Space, Traveller, or any other line. Spell questions are
  answerable only from Basic Set: Characters ch.5 and the Thaumatology books.
- Search **always returns something**. A confident-looking answer from the
  wrong book is the characteristic failure. Check the `book` field on every
  result before you cite it.
- Cite as `Book p.N`. N is the **printed folio**, not a PDF page index.

---

## 2. The four tools, and when each is right

| Question shape | Tool | Notes |
|---|---|---|
| "What are a broadsword's stats?" | `get_weapon("broadsword")` | Exact lookup on reconstructed stat rows. No ranking, so prose can't outrank the table. Returns *every* printing. |
| "What's on p. B273?" / chasing a cross-ref | `get_page(273)` | `book="B"` auto-resolves the Basic Set split (≤336 → Characters, ≥337 → Campaigns). Otherwise pass a book-name substring: `get_page(65, book="Low-Tech")`. |
| "How does X work?" | `search_rules(query, rephrasings=[...])` | Hybrid retrieval, RRF-fused across every phrasing you supply. |
| "Is this even in the corpus?" | `coverage()` | Call before reporting a miss. |

### The rephrasings rule matters more than it looks

Retrieval is weighted **0.2 dense / 0.8 BM25**. That is not arbitrary — it was
swept in `eval.py`. Pushing dense higher collapses stat lookups (hit@5 drops to
0.31 at pure dense) because a stat table states each fact exactly once and
embeds poorly, while chatty prose repeating a weapon's name wins on semantics.

The practical consequence: **a question in player vocabulary will miss unless
you also pass the book's own vocabulary.**

```
"how much damage does an axe do"  → rephrasings=["Axe sw+2 cut damage table"]
"can I attack twice in one turn"  → rephrasings=["All-Out Attack Double"]
"what happens when I'm stunned"   → rephrasings=["Knockdown and Stunning ... Do Nothing"]
```

Name the *mechanic*, not a synonym of the question. A rephrasing about the
wrong mechanic actively pushes good results down the list — if you don't know
the term, omit it.

Filters worth using: `book="Martial Arts"` to force a supplement,
`kind="table"` to suppress prose entirely when you want numbers.

---

## 3. What is indexed

| Book | Pages | Chunks | Prose | Table |
|---|---|---|---|---|
| Basic Set — Characters | 0–336 | 1454 | 1226 | 228 |
| Basic Set — Campaigns | 337–577 | 908 | 860 | 48 |
| Martial Arts | 1–257 | 1145 | 1112 | 33 |
| Thaumatology | 1–274 | 1220 | 1123 | 97 |
| Low-Tech | 0–161 | 740 | 610 | 130 |
| Social Engineering | 1–88 | 378 | 373 | 5 |
| Thaumatology — Ritual Path Magic | 1–56 | 236 | 226 | 10 |
| Loadouts — Low-Tech Armor | 1–49 | 234 | 139 | **95** |
| Low-Tech Companion 3 — Daily Life and Economics | 1–52 | 214 | 202 | 12 |
| Martial Arts — Gladiators | 1–52 | 205 | 200 | 5 |
| Thaumatology — Age of Gold | 1–46 | 204 | 204 | 0 |
| Martial Arts — Technical Grappling | 1–51 | 199 | 191 | 8 |
| Low-Tech Companion 2 — Weapons and Warriors | 1–40 | 179 | 153 | 26 |
| Social Engineering — Back to School | 1–43 | 174 | 169 | 5 |
| Social Engineering — Keeping in Contact | 1–41 | 167 | 167 | 0 |
| Low-Tech Companion 1 — Philosophers and Kings | 1–36 | 159 | 157 | 2 |
| Martial Arts — Yrth Fighting Styles | 1–38 | 155 | 155 | 0 |
| Low-Tech — Instant Armor | 1–21 | 120 | 33 | **87** |
| Martial Arts — Fairbairn Close Combat Systems | 1–24 | 89 | 88 | 1 |
| Thaumatology — Alchemical Baroque | 1–23 | 84 | 84 | 0 |
| Social Engineering — Pulling Rank | 1–21 | 82 | 77 | 5 |
| Thaumatology: Sorcery — Protection and Warning Spells | 1–15 | 52 | 52 | 0 |
| Martial Arts — Techniques Cheat Sheet | 1–7 | 23 | 11 | 12 |
| Martial Arts — Maneuvers 4e | 1 | 2 | 2 | 0 |
| Martial Arts Errata 4e | 1 | 1 | 1 | 0 |
| **Total** | | **8424** | **7615** | **809** |

Two books are almost pure table (Instant Armor, Loadouts) — go there for armor
kits, not for rules text. Five supplements contain **zero** tables; asking them
for numbers is a guaranteed miss.

---

## 4. Topical routing map

Chapter starts below are extracted from the corpus text itself. Use them to
pick a `book=` filter, or to jump straight in with `get_page()`.

### Basic Set — Characters (pp.0–336) — everything a player builds with
| p. | Chapter |
|---|---|
| 10 | 1. Creating a Character |
| 32 | 2. Advantages |
| 119 | 3. Disadvantages |
| 167 | 4. Skills |
| 234 | 5. Magic — **the only core spell list in the corpus** |
| 254 | 6. Psionics |
| 258 | 7. Templates |
| 264 | 8. Equipment — melee, ranged **and firearm** stat tables |
| 290 | 9. Character Development |

### Basic Set — Campaigns (pp.337–577) — everything the GM adjudicates
| p. | Chapter |
|---|---|
| 343 | 10. Success Rolls |
| 362 | 11. Combat — maneuvers, defenses, the core loop |
| 384 | 12. Tactical Combat — hex grid |
| 393 | 13. Special Combat Situations — surprise, mounted, fire |
| 418 | 14. Injuries, Illness, and Fatigue — knockdown/stunning, crippling |
| 445 | 15. Creating Templates |
| 455 | 16. Animals and Monsters |
| 462 | 17. Artifacts and Technology — includes enchantment costs |
| 486 | 18. Game Mastering |
| 505 | 19. Game Worlds |
| 523 | 20. Infinite Worlds |
| ~563 | Glossary |

### Martial Arts (pp.1–257)
| p. | Chapter |
|---|---|
| 5 | 1. History |
| 28 | 2. Characters |
| 63 | 3. Techniques |
| 96 | 4. Combat — the optional-maneuver expansions (Committed Attack, etc.) |
| 140 | 5. Styles |
| 211 | 6. Weapons and Equipment |
| 235 | 7. Campaigns |

Supplements: **Technical Grappling** (grappling concepts p.4, armed grappling
p.12, combat p.18, traits p.26, styles/lenses p.43) · **Gladiators** (games p.4,
styles p.12, arena rules p.21, narrative p.25, equipment p.34, campaigns p.40) ·
**Yrth Fighting Styles** (Ytarria p.4, styles p.12, components p.23, warriors
p.29, campaigns p.32) · **Fairbairn Close Combat Systems** (no chapter marks;
biography, Defendu, WWII close combat, period sidearms) · **Techniques Cheat
Sheet** (one big Techniques Table whose `Page` column points back into Martial
Arts) · **Maneuvers 4e** (single-page maneuver summary with B-page refs) ·
**Errata** (single page of corrections — check it before quoting Martial Arts).

### Low-Tech (pp.0–161) — TL0–4 gear and infrastructure
| p. | Chapter |
|---|---|
| 5 | 1. The Age of Labor |
| 17 | 2. Core Technologies |
| 31 | 3. General Equipment |
| 41 | 4. Information Technologies |
| 53 | 5. Weapons — **the largest weapon table set in the corpus** |
| 97 | 6. Defenses — armor |
| 118 | 7. Security and Covert Ops |
| 132 | 8. Mobility and Transportation |
| 144 | 9. Medicine and Surgery |

Companions: **1 — Philosophers and Kings** (kings p.4, philosophers p.13) ·
**2 — Weapons and Warriors** (evolution of gear p.4, weapons/armor p.12,
fortifications p.26, mobility p.32; carries weapon DR/HP rows) ·
**3 — Daily Life and Economics** (food p.4, animals p.14, heavy equipment p.16,
mining p.20, manufacturing p.22, shelter p.33, transport p.38, trade p.43,
occupations p.45).
**Instant Armor** (armor tables p.4, optional rules p.17) and
**Loadouts: Low-Tech Armor** (complete historical kits by culture — Kiribati,
Greek hoplite, etc., costed and totalled) are the fast paths to a full suit.

### Thaumatology (pp.1–274) — magic *systems*, not a spell list
| p. | Chapter |
|---|---|
| 6 | 1. What Is Magic? |
| 19 | 2. Minor Spell Variants |
| 64 | 3. Major Variations |
| 95 | 4. Material Magic |
| 121 | 5. Paths and Books |
| 166 | 6. Flexible Magic |
| 196 | 7. Magic Is Power (magic-as-advantages) |
| 215 | 8. Games of High Enchantment |

Supplements: **Ritual Path Magic** (learning p.4, performing p.14, advanced
p.23, grimoire p.38) · **Age of Gold** (pulp setting: p.5/15/26/39) ·
**Alchemical Baroque** (fairytale setting: p.4/10/15/19/22) ·
**Sorcery: Protection and Warning Spells** (defensive spells written as
advantage statistics, in the *Sorcery* format — these are **not** convertible
line-for-line to Basic Set spells, and the parent book `Thaumatology: Sorcery`
is not in the corpus).

### Social Engineering (pp.1–88) — the influence subsystem
| p. | Chapter |
|---|---|
| 5 | 1. Social Relations in Campaigns |
| 12 | 2. A Place to Stand (reference society) |
| 21 | 3. Face to Face (Influence rolls in depth) |
| 45 | 4. The Organization Man |
| 56 | 5. Moving the Masses |
| 68 | 6. From Persuasion to Force |

Supplements: **Back to School** (learners p.4, teachers p.17, organizations
p.25, campaigns p.34) · **Keeping in Contact** (who's connected p.4, how to
connect p.11, what makes a Contact p.23) · **Pulling Rank** (setting the price
p.4, asking for help p.9, "request granted" p.13).

---

## 5. The weapon index

`get_weapon()` reads reconstructed stat rows directly, bypassing ranking.

- **346 distinct weapon names**, harvested from **98 tables**.
- **177 of them appear in more than one book.** Supplements legitimately
  reprint core tables — Broadsword returns identically from Basic Set:
  Characters p.271 and Low-Tech p.65, plus a DR/HP row from Low-Tech
  Companion 2 p.23. Multiple printings are *not* a contradiction; report the
  one from the book the campaign uses.
- Rows per book: Low-Tech 343 · Basic Set: Characters 129 · Martial Arts 102 ·
  Low-Tech Companion 2 93 · Fairbairn 3.
- Coverage runs **TL0 through modern firearms** — `auto pistol, .45`,
  `assault rifle, 5.56mm`, `bazooka, 60mm` all resolve, from the Basic Set
  equipment chapter. Ultra-Tech weapons do not.
- A row beginning `or` is an alternate attack mode for the row above it
  (Broadsword `sw+1 cut` / or `thr+1 cr`), and is returned attached to it.
- On a miss, `get_weapon()` returns near-matches by substring. Try that list
  before concluding the weapon is absent.

Standard table shapes you will see:

```
TL | Weapon | Damage | Reach | Parry | Cost | Weight | ST | Notes          (melee, 55×)
TL | Weapon | Damage | Acc | Range | Weight | RoF | Shots | ST | Bulk | Rcl | Cost | LC | Notes
TL | Armor | Location | DR | Cost | Weight | LC | Notes                    (armor, 13×)
TL | Description | DR | Cost | Weight | Don | Holdout | Notes              (instant armor, 28×)
Common Name | Ethnic Name | Location | DR | Cost | Weight | Don | Notes    (loadouts, 33×)
Technique | Difficulty | Prerequisite | Default | Maximum | Damage | Page  (techniques, 10×)
Spell | College | Prerequisite | Count                                     (spells, 8×)
```

---

## 6. Failure modes — read this before trusting an answer

**1. Off-topic results look identical to on-topic ones.** A live example:
`search_rules("what happens when I am stunned", rephrasings=["Knockdown and
Stunning mental stun recover Do Nothing"])` returns the correct rule from
Campaigns p.420 and p.393 — and then, in third place, a page of *fiction* from
Social Engineering p.12 about an ambassador meeting a god. Nothing in the
output marks it as irrelevant. **Read the `book` field, every time.**

**2. Retrieval measures hit@5 = 0.83.** Roughly one question in six misses on
content that *is* present. Before saying "not in the corpus": retry with
different rephrasings, then `get_weapon()` or `get_page()`, then `coverage()`.

**3. About a third of tables lost their header.** 137 of 429 table records
(32%) begin with a line that is data, not a header — the printed table had its
header on a previous page, or the header was never a text run. Consequences:
- Column alignment in those tables can be off; sanity-check a stat line that
  looks wrong against `get_page()` for the same page.
- `get_weapon()` only sees tables whose header contains a literal `Weapon`
  cell. Weapons living in a headerless table are reachable **only** via
  `search_rules(..., kind="table")`.

**4. Extraction artifacts in names.** A few weapon keys carry trailing commas
or line-wrap damage (`assault carbine,`, `auto rifle, 7.62mm`, `50-man`).
Substring matching usually recovers them.

**5. Multi-column prose is interleaved.** Introduction and contents pages come
out of the PDF with columns shuffled mid-sentence (see Campaigns p.342). Body
text is fine; front matter is not worth quoting.

**6. Typographic punctuation.** The text is clean UTF-8 with zero replacement
characters, but it uses `’ – “ ” †` rather than ASCII. The BM25 tokenizer keeps
straight `'` and `-` only, so `don’t` tokenizes as `don` + `t`. In stat tables
`–` (en dash) means "no value" — it is data, not corruption. If you see `�` in
a terminal, that is the console, not the corpus.

**7. Front matter is skipped**, so page ranges start at the first content page
and printed folios do not equal PDF indices. `_stats.json` records the
`page_offset` per book if you need the mapping.

---

## 7. Citation format

Every chunk carries `book` + `printed_page`. Cite exactly what the result says:

> GURPS 4e - Basic Set - Campaigns p.420

Do not translate to the `B273` shorthand unless quoting text that uses it —
and note that shorthand spans both Basic Set volumes, which is why
`get_page(page, book="B")` splits at 336.

---

## 8. How the index is built (for maintenance, not for answering)

| File | Role |
|---|---|
| `pdf/*.pdf` | Source books. Gitignored — copyrighted, never committed. |
| `build_corpus.py` | PDF → `corpus/*.jsonl`, one record per page per type. Reconstructs tables from PDF geometry. Writes `corpus/_stats.json`. |
| `build_index.py` | Chunk + embed → `index/`. Prose 1600 chars with 240 overlap; tables 450 chars, header re-emitted on every split. Caches vectors by SHA so re-runs are incremental. |
| `search.py` | Hybrid BM25 + dense (`BAAI/bge-small-en-v1.5`), `ALPHA = 0.2`. Tokenizer preserves GURPS-shaped tokens: `sw+2`, `thr-1`, `$500`, `b273`. |
| `eval.py` | 30 known-answer cases (16 stat, 14 concept), each verified against the printed page. `--sweep` re-tunes ALPHA. |
| `gurps_mcp.py` | The MCP server. RRF fusion (k=60) across rephrasings. |
| `validate_corpus.py` | Corpus sanity checks. |

Chunk id format: `<book-stem>#p<printed_page>#<type>#c<n>`.

Rebuild after touching the corpus:

```bash
./pdf/.venv/Scripts/python.exe build_index.py
```

Re-check retrieval after any change to chunking or ALPHA:

```bash
./pdf/.venv/Scripts/python.exe eval.py --alpha 0.2
```
