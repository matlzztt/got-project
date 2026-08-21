# characters/ — the roster, and where things go

Campaign material for a GURPS 4e *A Song of Ice and Fire* game. The rest of the repo
(`corpus/`, `index/`, `search.py`, `gurps_mcp.py`, `DATABASE.md`) is the rules-lookup MCP
server and has nothing to do with this folder — see the root `README.md` and `DATABASE.md`
for that side.

**Stürm's folder is the mature one.** Its [`STATUS.md`](sturm/STATUS.md) is the model every
other character folder should grow toward, and it is the *only* file in this repo that
carries a premise-level override. Read it before touching anything under `sturm/`.

---

## The roster

| Character | Player | Folder | Live sheet | Pts |
|---|---|---|---|---|
| **Stürm** | *the user* | [`sturm/`](sturm/) | [`gcs/Stürm.gcs`](../gcs/Stürm.gcs) | 200 |
| **Bryan Stark** | Lucca | [`bryan stark/`](bryan%20stark/) | *none yet* — PDF only | 200 |
| **Mareth Sharpbend** | Caio | [`mareth sharpbend/`](mareth%20sharpbend/) | [`gcs/Sharpbend.gcs`](../gcs/Sharpbend.gcs) | 206 |
| **Alys Dustin** | — | [`alys dustin/`](alys%20dustin/) | [`gcs/Alys Dustin.gcs`](../gcs/Alys%20Dustin.gcs) | 200 |

**Alys Dustin is not in play.** She was built from a brief and has no session appearances;
she is not part of the hunt in [`sturm/canon/PLAY_LOG.md`](sturm/canon/PLAY_LOG.md).

### NPCs

NPCs get a `.gcs` in `../gcs/` but **no folder here** — they are written up inside Stürm's
canon, chiefly [`The_Yol.md`](sturm/canon/The_Yol.md) and
[`Yol_NPC_Cheatsheet.md`](sturm/canon/Yol_NPC_Cheatsheet.md).

| NPC | Pts | Who |
|---|---|---|
| Mentash *(line-stone)* | 180 | Yarga. Taught Stürm; keeping something from him |
| Surubash *(herd-head)* | 180 | Herd-head, wargs one of his dogs. **Missing since session 1** |
| Ashköl *(food-water)* | 150 | Yarga. Speaks for the Turchin to outsiders |
| Qanbash *(blood-head)* | 150 | Yarga. Drilled Stürm on the northern rite |
| Suruchin *(dog-wolf)* | 73 | The herd dogs — one statblock, nine live animals |

---

## Where things go

```
characters/<name>/          folder name = lowercase full name, spaces kept
├── STATUS.md               read-first, premise + what is authoritative. Stürm only;
│                           add one when a character outgrows a single file.
├── BACKLOG.md              issues and expansions. Stürm only, same reason.
├── canon/                  THE LIVING CANON. Markdown, editable, authoritative.
│                           PDFs rendered here by ../../build_handouts.py are gitignored.
├── mechanics/              sheet PDFs and the rules docs a build depends on
├── reference/              NOT OURS. The GM's material, verbatim. Read-only by convention.
├── handouts/               frozen PDFs with no source file. Cannot be edited.
├── stories/                fiction. Numbered chronologically in the character's life,
│                           not in writing order. Subordinate to canon/.
└── art/
```

Only `canon/` is required. **Do not create empty folders** — add one when it has a file to
hold. Bryan Stark has `canon/` + `mechanics/`; Mareth has `canon/`; that is correct.

### The rules that decide disputes

1. **`.gcs` beats every document, for anything numeric** — *provided its own point total is
   internally consistent.* It recomputes, so it cannot drift against itself the way prose
   can. When a sheet and a document disagree, the document gets corrected. Check the total
   before trusting the file; `sturm/STATUS.md` records a session where it was 198 while
   declaring 200, and a file in that state is authoritative over nothing.
2. **`canon/*.md` beats `handouts/*.pdf`**, because the Markdown is later and can be fixed.
3. **An export is a photograph, not the file.** GCS exports whatever is in its window, not
   what is on disk. Diff every export against the `.gcs` before handing it to anyone.
4. **Prose files never silently supersede each other.** When one draft replaces another,
   the old one gets a `SUPERSEDED` banner pointing at the replacement (see
   [`alys dustin/concept.md`](alys%20dustin/concept.md)) — it does not get deleted, and it
   does not get left looking current.

### Two standing constraints from `sturm/STATUS.md`

- **Scope:** we develop **Stürm's side only** — the Turchin, the Yarga, his party, his
  allies. House Locke, the Andal warlords, the Boltons and Winterfell are GM territory.
  Name an outside NPC, place them, and stop.
- **Backups:** one rolling `.gcs.bak`, overwritten each time. Never `.bak2` … `.bak13`;
  fourteen of those accumulated once and all fourteen had to be deleted at once because
  nobody could reconstruct which was which. Git is the history; the `.bak` is one-step undo.

---

## Sheets live in `../gcs/`, not here

Every `.gcs` is in the repo-root [`gcs/`](../gcs/) folder, PCs and NPCs alike — that is
where the GCS application opens them and what `sturm/STATUS.md` cites by absolute path.
A character's folder holds *documents about* the character; `gcs/` holds the character.

`gcs/gcs.exe` (64MB), `gcs/gcs.wiki/`, and `gcs/*.png` sheet renders are gitignored.
