# Stürm — status

**Last updated:** 2026-08-17. **Read this before touching any other file in this folder.**
Work list is in [`BACKLOG.md`](BACKLOG.md).

> # THE PREMISE CHANGED — 2026-08-17
>
> ## **Stürm has not been cut.**
>
> He is **Menkhu** (line-knower), the second grade, earned at sixteen. He is *not*
> Yargachin (priest) and is not özkes (self-severed). Twenty days ago, at the Bosgel, he
> stood up and asked. **Baghirtash** (liver-stone), the Bashyargachin, did not refuse him —
> the order has no mechanism for refusal and is proud of it — and did not let him into the
> pit either. He said **"not yet. When you come back."** Nobody has a word for that,
> because it has never been done.
>
> **This overrides every earlier statement in this folder, including the PDFs, including
> the v2 character sheet, and including anything I wrote before this date.** Where an old
> document says he is cut, ordained, özkes, healing, or wearing a scar, the old document is
> wrong and has either been rewritten or is listed as superseded below.
>
> **What replaced the wound clock.** There is no closing wound. There is a **road**: camp
> breaks day 32, the grove is ~day 42, and everything he can still be — husband, father,
> heir, a man who walks away — ends when he arrives. The old clock ran down toward a scar
> without him doing anything. The new one requires him to keep choosing it, every morning,
> with nothing forcing him. Same pressure, opposite direction.
>
> **Two knock-on facts settled the same day:**
> - **He was *Offered*, not Given** — he walked to the grove alone as a child. The old
>   "village tribute" reading never fitted a steward's son and is gone.
> - **Party grades:** three Yargachin and four Menkhu, not four and three. Still 21 Turchin,
>   still 26 all told.

---

## The folder

```
characters/sturm/
├── STATUS.md         <- you are here. Read first.
├── BACKLOG.md           Issues to solve, and expansions worth doing.
├── canon/               The living canon. Markdown, editable, authoritative.
│                        PDFs rendered here by ../../build_handouts.py are gitignored.
├── reference/           Not ours. The GM's material, kept verbatim so we stop
│                        misremembering it. Read-only by convention.
├── handouts/            Frozen PDFs. No source files exist; cannot be edited.
├── mechanics/           The character sheet and the rules it depends on.
├── stories/             Fiction. Numbered, chronological in his life, not in
│                        writing order. Subordinate to canon/ — a story may not
│                        settle a question canon marks as open.
└── art/
```

**Rule of precedence:** `canon/*.md` beats `handouts/*.pdf` wherever they disagree,
because the Markdown is later and can be corrected. The PDFs are historical.

**For anything numeric, `Stürm.gcs` outranks every document here** *(set 2026-08-16)* —
**provided its own numbers are internally consistent.** It recomputes, so it cannot drift
against itself the way prose can. When the sheet and a document disagree, the document is
what gets corrected.

> **The caveat is doing real work.** On 2026-08-16 the file was *not* consistent: it spent
> 198 while declaring 200. A file in that state is not authoritative over anything — it is
> a file mid-edit, and the right move is to reconcile it against the last coherent
> statement of the build (then, `mechanics/Sturm_GURPS_Character_Sheet_v2.pdf`) rather than
> to propagate its numbers outward. Check the total before treating the sheet as the truth.
> Full account: `BACKLOG.md` I11.

---

## What is authoritative

### The character

| File | Status |
|---|---|
| `C:\GOTProject\gcs\Stürm.gcs` | **The live character.** 200 points, balanced, verified. It recomputes; it wins over any printed sheet. |
| `canon/Stürm.pdf` | **The GCS export.** 4 pages, exported from `Stürm.gcs`. This is now the printed sheet; re-export it here after any change to the .gcs. **Check it before trusting it** — see the warning below. |
| `mechanics/Sturm_GURPS_Character_Sheet_v2.pdf` | **Superseded as the sheet** *(2026-08-17)*, kept for pages 5–6, which are the four-pass changelog and exist nowhere else. Its front pages still say *"YARGACHIN · ÖZKES THIS SEASON"* and are wrong. |

> ### The export can lie, and on 2026-08-17 it did twice
> Two exports were made that afternoon and **neither matched `Stürm.gcs`**. The first still
> carried `Neutered` and `Tends the wound`; the second dropped `Neutered` but kept `Tends
> the wound` and never gained the two replacement quirks — a four-quirk, **201-point** build
> that existed only in one GCS session's memory and was never saved. The `.gcs` on disk was
> correct throughout and still totals 200.
>
> **The rule this earns:** the export is a photograph, and GCS will photograph whatever is
> in its window, not what is on disk. **Diff every export against the .gcs before handing it
> to anyone** — `Rehearses the cut`, `Will not say 'when'`, and a level of **14** on both
> Targeted Attacks are the three things to look for.
>
> **And `canon/*.pdf` is gitignored** (`characters/**/canon/*.pdf`, for the
> `build_handouts.py` renders). The export lands inside that rule, so it will never be
> committed. Either keep exporting it as a build artefact and treat the `.gcs` as the only
> thing worth backing up — the correct choice — or add an explicit `!canon/Stürm.pdf`
> exception. Do not assume it is in git because it is in `canon/`.
| `mechanics/GURPS_GOT_Wargs_Skinchangers_GreenSight_.pdf` | The supernatural rules. Governs everything in `canon/Yak.md` §8. |

### The canon

| File | What it is |
|---|---|
| `canon/Sturm_Knives_GM.md` | **GM-facing.** The ten knives — the levers the table can pull on him. Written for a GM who knows ASOIAF and nothing else about this material: the knives are **people**, not doctrine. Keep it that way. |
| `canon/Turchin_GM_Handout.md` | **GM-facing.** The people, the myth, the Yarga, the levers. |
| `canon/The_Yol.md` | **The retinue.** Twenty-six on the road — 21 Turchin plus the Reed Lord's five. Also names the language — **Kesmen** (cut-lines) — and carries the master lexicon in §12. |
| `canon/The_Grey_Water.md` | **Hollan, Reed Lord of the Grey Water** — the ally in the column, his daughter Jyana, and Erren the steward. |
| `canon/Yak.md` | **The crow, the green dreams, the dream-warging**, and the two people in the column who are further along than he is. |
| `canon/PLAY_LOG.md` | **What actually happened at the table.** One dated section per session — prep drifts forward from here, this is the record of what the table did to it. Session 1 logged 2026-08-20. |
| `handouts/Sturm_Compendium.pdf` | The settled record behind the handouts. **Still authoritative except where superseded** — see below. |
| `reference/Oldcastle_GM_Roster.md` | **The GM's, not ours.** House Locke and the surrounding holdings, verbatim. Take outside NPC names from here and nowhere else. |

---

## The scope rule *(2026-08-16)*

**We develop Stürm's side only** — the Turchin, the Yarga, his party, his allies, his own
relationships. House Locke, the Andal warlords, the Boltons and Winterfell are **GM
territory** and are not to be developed. Where a document needs an outside NPC it names
them, places them, and stops. Full statement and the handover list: `BACKLOG.md`.

---

## What the premise change did to the sheet *(2026-08-17)*

**The build is still exactly 200: attributes 140 + traits −15 + skills 75, five quirks.**
Verified after the edit. Two quirks changed and nothing else moved.

| Was | Is | Why |
|---|---|---|
| **Neutered** [−1] *(LTC1 p.24, "immune to seduction")* | **"Will not say 'when'"** [−1] | He is not neutered. He cannot put the cut in the future tense aloud — always *"if the Bashchin allows it"*, never *"when"* — and men have started to notice. **He is now seducible, and Jyana is twenty-one and twelve feet away.** |
| **"Tends the wound"** [−1] | **"Rehearses the cut"** [−1] | There is no wound. Every night, privately, with the tashyar in his hand and the lines already on him. He has never broken skin. Same slot, same secrecy, pointed forward instead of back. |

**Religious Rank 1 and Clerical Investment did not change, and this is deliberate.**
Rank 1 = **Menkhu**, one of some two hundred. **Yargachin is Rank 2** and costs 5 more —
that is what the cut buys, and it is the campaign's own upgrade. Clerical Investment covers
a licensed opener who may perform the Kölyarga (the lesser rite), which he did at sixteen.
Nothing had to be refunded.

**The three Vows are now labelled in the .gcs against the yasakh they encode** (they never
were; the mapping only existed in the v2 PDF, p.2):

| Trait | Yasakh |
|---|---|
| Disciplines of Faith (Ritualism) [−5] | **1st** — nothing whole enters him unopened |
| Vow (Great) [−15] | **3rd and 4th** — may not open unasked; **may not refuse a request to open** |
| Vow (Minor) [−5] | **5th** — may not name the opened |
| Vow (Major) [−10] | **6th** — may not sleep on hard ground |

**Ruling taken, and it is load-bearing:** *the yasakh follow the licence to open, not the
castration.* So 1, 3, 4, 5 and 6 bind a Menkhu and are live on him now. **The 2nd is
dormant** — it binds the officiant at the Qanyarga, which he cannot perform. If this ruling
is reversed, the fourth yasakh stops working and half the table-facing material with it.

**Backup before the edit: `Stürm.gcs.bak12`.**

---

## Superseded — do not read the old version as current

- **THE CUT HAS NOT HAPPENED** *(2026-08-17)*. Rewritten in `canon/Turchin_GM_Handout.md`
  (the Yarga's grade table, the whole STÜRM section, the levers), `canon/The_Yol.md` (§1
  clock, §3 counts, §5→§6 — he moved out of the priests' section into the Menkhu's — §6
  Mentash and Yarkün, §9 Erren, §11, §13, §15), `canon/Yak.md` (§3 is now the night he was
  told to wait, §5's whole argument, §9), `canon/The_Grey_Water.md` (§4 Jyana, §4b Erren,
  §6) and `canon/Sturm_Knives_GM.md`. **`handouts/Sturm_Compendium.pdf` and
  `mechanics/Sturm_GURPS_Character_Sheet_v2.pdf` still say he is cut and cannot be edited** —
  the v2 sheet's header literally reads *"YARGACHIN OF THE TURCHIN · ÖZKES THIS SEASON"*.
  Treat both as historical on this point. `BACKLOG.md` I12.
- **Mentash no longer outranks-in-reverse.** The old entry had him standing below his own
  ordained pupil and calling him *priest* every time. They are the same grade now. What
  replaced it is better: he has known since the boy was eleven that Stürm dreams true, he
  said nothing for eight years, and he is the only man in the column with a theory about
  why the Bashchin said wait — one in which his own silence is the cause.
- **Stürm was Given** → **Offered**. `canon/The_Grey_Water.md` §4b and `canon/The_Yol.md`
  §9, §11. The faction line flips: he is Ashköl's, not Qanbash's, and Qanbash is the man
  training him for ten days.
- **`canon/Yak.md` §8 said the supernatural was unbought.** It was the last live copy of the
  I6 error — Animal Companion, Warg Dreams and Green Sight are on the sheet and inside the
  200. Corrected. Only Warg [15] and Skinchanger [20] remain.

- **The campaign opening has moved twice.** `Sturm_Compendium.pdf` §7 derives it as *a
  Bosgel at Umakhtamar, every Yargachin in one place* — wrong. An intermediate version put
  it at a war muster at **Oldcastle** — also wrong, and now gone.
  **Current:** play opens on a **forest track east of Oldcastle**, day 20, still moving.
  Lord Jory Locke has called a **ten-day hunt for his son Servan's twentieth**; twenty-one
  Turchin have come to perform **northern rite, not bog rite**, and Stürm attends the heir
  and sits his vigil. Correct account: `canon/The_Yol.md` §1–§2.
- **The Reed Lord is an ally, not a rival.** Hollan of the Grey Water travels *in the
  column* with his daughter and three men. `canon/The_Grey_Water.md` was rewritten to match
  and its household/politics sections handed to the GM.
- **One handout was rebuilt, not two.** `Turchin_GM_Handout.pdf` and
  `Sturm_Player_Sheet.pdf` were both deleted 2026-08-16 (intentionally). Only the first was
  reconstructed, as `canon/Turchin_GM_Handout.md`. **`canon/Sturm_Player_Sheet.md` does not
  exist** — earlier versions of this file listed it as authoritative, which was wrong.
  There is currently **no player-facing document at all**. See `BACKLOG.md` I10.
- **Both Portuguese translations are gone.** `Sturm_Ficha_do_Jogador_ptBR.pdf` and
  `Turchin_Guia_do_Mestre_ptBR.pdf` were deleted the same day and are not recoverable.
  See `BACKLOG.md` I3.
- **The Locke names were wrong** *(fixed 2026-08-16)*. Canon said Lord "Joryh" and a son
  "Harlon". The GM's roster gives **Lord Jory** and his heir **Servan**; "Harlan" is an
  eight-year-old Loudwind. All 15 occurrences corrected. Source of truth is now
  `reference/Oldcastle_GM_Roster.md`.
- **The wound clock said both twenty and twenty-two days** *(fixed 2026-08-16; **the wound
  clock itself is gone as of 2026-08-17** — there is no wound)*. The day-count survives it
  unchanged and still matters: play opens **day 20**, day 0 is the Bosgel, day 22 is when
  camp is made, and 22 had leaked into three statements of the interval.

---

## The build at a glance

ST 10 · DX 12 · IQ 14 · HT 11 · Per 15 · Will 14 · HP 10 · FP 11
**Basic Speed 6.00 · Move 6**

| Block | Points |
|---|---|
| Attributes | 140 |
| Traits (40 advantages + 5 language − 55 disadvantages − 5 quirks) | −15 |
| Skills (21 entries) | 75 |
| **Total** | **200** |

> **Accounting note.** GCS puts Languages in the *Trait* list (GURPS treats Language as an
> advantage), so GCS reads **traits 40 / skills 75**. The PDF prints languages inside the
> skills block for **skills 80**. Same 200 either way — don't "fix" one to match the other.
>
> **Reputation is modelled differently in the two, and it moves these subtotals.** The .gcs
> carries **two** entries — Good Reputation [+5] and Bad Reputation [−5], each 3 levels at
> ×1/3 for **±3 reactions**. The v2 sheet carries **one** multifaceted Reputation [0] at
> the same ±3. They are the same character; B28 permits either. Both net to zero, so the
> 200 is unaffected, but the .gcs therefore reads advantages **40** and disadvantages
> **−55** where the PDF reads **35** and **−50**. That split is **cosmetic** — see
> `BACKLOG.md` I5, resolved — and it is the only reason the disadvantage total appears to
> breach the −50 cap.

**Combat:** Dodge 10 · Parry 11 · Block 12 (13 retreating, 14 All-Out Defense) · DR 1
Both defence numbers include the parrying buckler's DB 1 **and** its separate +1 to Block
(Low-Tech p.116). GCS shows DB as a *conditional modifier*, so it displays Dodge 9 / Parry
10 / Block 10 with a +1 note — that is not a bug.

| Weapon | Skill | Damage |
|---|---|---|
| Reflex Bow | 14 | 1d+1 imp, 200/250, Acc 3 |
| Targeted Attack (Bow/Vitals) | 14 | 1d+1 imp ×3 |
| Spear, one-handed | 14 | 1d imp |
| Targeted Attack (Spear Thrust/Vitals) | 14 | 1d imp ×3 |
| Knife (Large, bronze) | 12 | 1d-2 imp / 1d-2 cut |
| Parrying buckler | 14 | 1d-3 cr |

---

## Standing constraints — carry these into any future session

1. **Protect the intellectual / medical / esoteric core.** The founding brief, never
   revoked. Untouchable: Esoteric Medicine 15, Surgery 14, Poisons 15, Fortune-Telling
   (Augury) 14, Professional Skill (Butcher) 14, Religious Ritual 13, Theology 12,
   Naturalist 13, Per 15, Will 14, IQ 14.
2. **He is bow-first.** He opens every fight with the bow from cover. This reorders every
   recommendation — ST matters more than it looks, because a bow's damage comes off the
   *bow's* rated ST and his personal ST caps what he can draw.
3. **Disadvantages are at the −50 cap exactly.** No room for more. All 5 quirk slots used.
   *(The .gcs displays −55 because it splits Reputation into a +5 advantage and a −5
   disadvantage rather than carrying one multifaceted [0]. The two cancel; the real
   disadvantage load is −50. See the accounting note above and `BACKLOG.md` I5.)*
4. **IQ 14 is locked.** Twelve skills run off it; dropping to 13 is a net loss of 15 points.
5. **The skills list is at its floor.** Further cuts hit Surgery or Stealth — the two
   numbers the concept rests on. Do not cut them without the player explicitly choosing it.
6. **The supernatural is BOUGHT AND PAID FOR.** ~~Written but unpaid-for.~~ *(Corrected
   2026-08-16 — this constraint was simply wrong, and it was wrong in a way that nearly got
   25 points cut off a legal sheet.)* The v2 sheet's own **ADVANTAGES — 35 POINTS** block
   lists **Animal Companion (raven) [5] · Warg Dreams [5] · Green Sight [15]**, and the
   .gcs carries all three. They are inside the 200. `canon/Yak.md` is describing traits the
   character actually has. **Do not remove them to "restore" a 200-point build** — the
   build is already 200 *with* them.
   What is genuinely still unbought is the rest of the road: Warg [15] and Skinchanger
   [20]. See the upgrade road below.

---

## Rules errors found and fixed (do not reintroduce)

| Was | Is | Source |
|---|---|---|
| Disciplines of Faith (Ritualism) −10 | **−5** | B132 — the −10 belongs to Monasticism and Mysticism. Made the character quietly 5 points over. |
| Net DX/Average | **DX/Hard** | B211. One point only reaches 10, which is why the skill was eventually cut. |
| Knife thrust 1d-3 imp | **1d-2 imp** | Reach C,1 and 1 lb both describe a *Large Knife* (thr imp). |
| Targeted Attack to the **neck** | to the **vitals** | B399 — the neck's wounding bonus applies to crushing, corrosion and cutting only. |
| Both Targeted Attacks had **no `default` block** | default **= parent skill −3** | The techniques could not resolve a level at all. A technique defaulting to a skill *at a penalty* tops out at the parent skill (Martial Arts p.93; Basic Set p.230), so 4 points buys default+3 = skill = **14**. The Master Library row carries `limit: -1`, but GCS only enforces `limit` when `limited: true`, which it is not. |
| Reputation at **level 1, "Almost everyone" (×1)** — i.e. only **±1** reaction | **3 levels at ×1/3** — **±3** reactions, same ±5 points | B26–28. Cost is 5 points per ±1 reaction, then × the size of the group; a *small class of people* is ×1/3. The old setup cost the same and silently delivered a third of the reaction every narrative document promised. |
| Surgery carried the library's **prereqs** (First Aid or Physician) | **prereqs removed** | He has neither. The −5 for lacking Physician is bought off by Esoteric Medicine (Menkhu) at 12+ (LT p.152) — a ruling GCS cannot express, so the prereq check only produced a false warning. Removing it changes no level, no cost, and no default. |

---

## Decision log — five passes, all inside 200 points

**Pass 1 — the free retune.** Basic Speed 5.75 → 6.00 (both Dodge and Move round down);
Spear 13 → 14 (Parry is 3 + half skill, so odd levels waste half a point); technique
retargeted neck → vitals. Paid for by four new quirks, Judo + Choke Hold, and Diagnosis.

**Pass 2 — the pending list, GM-approved.** Reflex Bow replaces the Regular Bow (thr+3 at
the same rated ST 10 → 1d+1 instead of 1d−1, Acc 3, range 200/250, for a quarter-pound;
17% → 50% chance of getting an arrow through mail). Fast-Draw (Spear) and Fast-Draw
(Arrow) added. Paid for by Garrote, Thrown Weapon (Spear) and Boating.

**Pass 3 — corrections + combat trim.** The four rules fixes above; Duty (the Yarga; 9 or
less) [−5] added. Cut Tracking, Swimming, Fast-Draw (Buckler) → **Bow 13 → 14**.

**Pass 4 — the last lateral skills.** Cut First Aid (defaults to 12 off Esoteric Medicine),
Pharmacy (Herbal) (Poisons 15 covers it), and Net (unreliable at 10; the item went with
it) → **Targeted Attack (Bow/Vitals) at 14**.

**Pass 5 — the repair pass, 2026-08-16.** Not a design pass. The .gcs had been left
mid-edit at **198** points: Surgery [8] and Observation [2] had gone missing, and Spear had
been pushed to [16]/DX+4 with nothing recorded to justify it. Restored both skills from the
Master Library, returned Spear to [8]/14, and gave both Targeted Attack techniques the
`default` block they had never had. **21 entries, 75 skill points, 200 total.** No design
decision was made or reversed — this pass only put back what the file already claimed to
have. Full detail in `BACKLOG.md` I11.

> **The Spear-16 bump was deliberate, and has been resolved in favour of Surgery.** The
> player had deleted Surgery and moved its 8 points into Spear; that trade nets to zero,
> which is why the shortfall was only 2 — **Observation had been lost separately**, and it
> was the whole of the 198. Asked, the player kept the restored arrangement: **Surgery 14,
> Spear 14.** The two cannot both be raised on a 200-point sheet.

### What was defended, and why
- **Naturalist** — it is what finds the belladonna. Cutting it would have been cutting the
  poison, which is cutting the combat.
- **Butcher, Religious Ritual, Theology, Fortune-Telling** — the office, not hobbies.
  Augury 14 is how a nineteen-year-old says things to a war council.
- **Survival (Swampland), Camouflage, Observation, Stealth** — ground and concealment are
  how a crannogman fights. Combat skills in bog clothing.
- **Written Westerosi** — a bog priest who can read is the whole reason a southerner will
  ever correspond with him.

---

## Working notes for editing the GCS file

- **CLOSE GCS FIRST.** It holds the character in memory and will overwrite external edits
  on its next save. This happened once mid-session and silently reverted a completed
  change; it was only caught because a point total came out 5 short.
- **Backups: one file, `Stürm.gcs.bak`, and nothing else** *(set 2026-08-17)*. Before any
  edit, copy the `.gcs` over that name, replacing whatever was there. **Do not append
  numbers or dates.** The old `.bak` … `.bak13` scheme reached fourteen files whose
  provenance nobody could reconstruct, and all fourteen were deleted at once — see the
  deletions in git. Git is the long-term history; the `.bak` is a one-step undo for the
  edit in progress and nothing more.
- **Sourcing items from the Master Library by hand** (at `C:\Users\mvlaz\GCS\Master
  Library`): copy the row out of the `.skl` / `.adq` / `.eqp`, give it a fresh local `id`,
  and attach `source: {library, path, id}` where `id` is the *library row's* id. Where the
  library uses an `@Placeholder@` specialisation, keep the template and set `replacements`.
  This is exactly what dragging does. All 21 skills are currently sourced this way.
- **Source the *leaf* row, never the container.** Both Targeted Attacks were sourced against
  `SgcglEHZkhUValLIV` — "Targeted Attack", a Master Library **folder** with nine children and
  no mechanics of its own — instead of the leaf `q9-hbfNEGLwZ9u-f9`, *Targeted Attack
  (@Skill@ @Attack@/Vitals)*. A container carries no `default` and no `limit`, so GCS had
  nothing to resolve and printed both techniques with **no level at all**. It looks like a
  valid row in JSON and fails silently. Fixed 2026-08-17; see `BACKLOG.md` I11.
- Trait point values can hide in modifiers: Religious Rank read 10 because the library's
  optional *"Replaces Status"* modifier (+5/level) was enabled by default. Check modifiers
  before assuming a level is wrong.
- **The `.gcs` now carries rules notes, not just traits** *(2026-08-17)*. GCS v5 notes are
  `{id, markdown, reference, children}`; a container is inferred from `children`, and
  **notes cost 0 points**, so they cannot disturb the 200. Reference codes follow the
  Master Library: `B217`, `MA56`, `LT149`, and `LTC1:16` — Companions use a colon, the
  core books do not.

---

## The trance rules live in the .gcs *(2026-08-17)*

**`notes[0]` — "TRANCE — the technologies of the sacred"**, seven children, all cited to
Low-Tech Companion 1 p.16. Zero points; every roll uses a skill he already has.

Three findings out of it that change how he is played:

1. **The meditation route is closed.** Trance by reduced sensory input rolls against the
   seeker's **Meditation-4**. He has no Meditation; it is Will/Hard defaulting to Will-6
   (B207), so 14−6 = 8, and the trance roll is **4**. The sensory-overload route rolls
   against the **officiant's Religious Ritual-4** — his is Turchin 13, so **9**. He gets
   there by drum, never by silence.
2. **He is the guide, not the guided.** A guide's successful Religious Ritual roll gives a
   *different* trance-seeker +1 (crit +2). At 13 he succeeds ~84%. The man who cannot reach
   trance alone is the best instrument in the column for opening someone else — which is
   precisely a Menkhu (line-knower).
3. **Belladonna is not a trance bonus.** Mild drugs give +1; hallucinogens instead produce
   the altered state *directly* (treat as hallucinating, B429), and the officiant's
   Religious Ritual roll is what **frames what it meant**. He does not read the vision — he
   authors it. Naturalist 13 finds it, Poisons 15 keeps the dose survivable.

> **One ruling is needed before this sees play.** The overload rule names the
> ***officiating*** priest, and it is written for a priest putting a congregation under.
> **Whether Stürm can officiate his own trance is not stated anywhere in the text.** Both
> readings hold — he is the one drumming, so it is his roll; or an officiant works on
> someone else by definition, so he needs Mentash. It decides whether he can trance at all
> unaccompanied. Settle it off the table.

**Also flagged in the note:** his Fortune-Telling is **(Augury) 14** — birds and natural
omens — **not (Dream Interpretation)**, which is what B188 names for reading what comes
back. Nobody in the column can currently interpret it. If points ever free up, that
1-point skill beats Meditation, which would cost 4 to improve a free 9 into a 10.

---

## The upgrade road

**Not yet taken, in rough priority:**

1. **ST 11 then 12** — the only buy that raises both the bow he can draw and his spear
   thrust.
2. **Combat Reflexes** [15]
3. **HT 12**, then HP
4. **Warg** [15] → **Skinchanger** [20] — the remaining 35 points of the supernatural road.

> **The first three rungs are already bought.** ~~Animal Companion (Raven) [5] → Warg
> Dreams [5] → Green Sight [15]~~ are **on the sheet and inside the 200** — see constraint
> 6. Earlier versions of this list showed all five rungs as unpurchased, which is what fed
> the "25 unpaid points" error. Only Warg and Skinchanger remain.
>
> **Prerequisite note.** Both Warg *and* Warg Dreams require **Animal Companion [5]**,
> which is why it is first on the road. That prerequisite is satisfied. Full accounting in
> `canon/Yak.md` §8.
