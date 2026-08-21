# Stürm — backlog

**Issues to solve, and expansions worth doing.** Read `STATUS.md` first.

> ## SCOPE RULE *(set 2026-08-16)*
>
> **We develop Stürm's side only** — the Turchin, the Yarga, his party, his allies, and his
> own relationships. Everything else is the GM's, and we do not touch it.
>
> **Off limits:** House Locke and its household · the seven Andal warlords and the Sevenstar
> title · the Boltons · Winterfell and Theon Stark's plans · any outside power's internal
> politics.
>
> **The line on shared characters:** *Stürm's relationship to an outside NPC is ours; that
> NPC's own character, family and motives are the GM's.* "Stürm sits vigil with the Locke
> heir all night and neither may speak" is ours to write. Who the heir is and what his
> father is playing at are not.
>
> When a document needs an outside NPC: name them, place them, and stop. Hand the rest over
> in writing rather than leaving a gap that invites filling.

Two lists. **Issues** are things that are wrong, missing, or inconsistent right now.
**Expansions** are things that are absent but not broken. Each item is scoped so it can be
picked up cold in a future session.

Priority: **P1** blocks play or risks losing work · **P2** will bite within a few sessions ·
**P3** worth doing when convenient.

---

## ISSUES

### I12 — The premise changed: he has not been cut · **applied 2026-08-17** · P1
Stürm is **Menkhu** (line-knower), not Yargachin (priest). He asked at the Bosgel twenty
days ago; Baghirtash (liver-stone), the Bashyargachin, told him **"not yet — when you come
back."** Full statement at the top of `STATUS.md`, which overrides everything else in the
folder. Six documents and the `.gcs` were rewritten the same day; the sheet is still 200.

**What is still wrong:**
- `handouts/Sturm_Compendium.pdf` — no source file, says he is cut throughout. Only I2 fixes
  this.
- **`canon/Stürm.pdf` — the export is stale · P2 · open.** Two exports were made on
  2026-08-17 and neither matches the file. The 00:33 one still had **Neutered** and **Tends
  the wound**; the 00:44 one dropped Neutered but kept **Tends the wound** and never gained
  `Rehearses the cut` or `Will not say 'when'` — a four-quirk, 201-point build that existed
  only in that GCS session's memory. **It was never saved; `Stürm.gcs` on disk is correct
  and GCS is now closed.** No data was lost.
  **Do:** open `Stürm.gcs` and export to `canon/Stürm.pdf` again — GCS 5.46 has no
  command-line PDF export (`-text <template>` only), so this step needs the GUI. The open
  will also resolve the two techniques (I11). **Then check the export shows `Rehearses the
  cut`, `Will not say 'when'`, and a level of 14 on both Targeted Attacks** before handing
  it to anyone. Every export so far has disagreed with the file it came from.
- **`canon/*.pdf` is gitignored**, so the export is not covered by any backup. See the box
  in `STATUS.md`.
- Nothing else in `canon/` is known to be stale. The sweep on 2026-08-17 found no surviving
  claim that he is cut, ordained, özkes, healing or scarred.

**Two questions deliberately left open**, and the campaign should not answer either early:
*why* Baghirtash deferred him, and whether this hunt is the test Stürm has privately decided
it is.

### I1 — Not all of this folder is in git · **partly fixed** · P1
~~`characters/` is untracked.~~ **`sturm/` entered git in commit `ba53109`** (2026-08-17).
The five PDFs deleted on 2026-08-16 were unrecoverable by any means except the Recycle Bin,
which is luck, not a backup. Everything here is hand-written and irreplaceable.

**Still untracked as of 2026-08-20**, and this is the live risk:
`canon/PLAY_LOG.md` · `canon/Yol_NPC_Cheatsheet.md` · `reference/GM_Arrival_Hewett_Reed.md` ·
the whole of `stories/` (ten pieces of fiction) · the three other character folders ·
and seven NPC `.gcs` files in `../../gcs/`.
**Do:** commit them.

**Watch:** `mechanics/Sturm_GURPS_Character_Sheet_v2.pdf` is 14.9 MB. Either accept it,
strip the embedded art before committing, or add just that one file to `.gitignore` and
keep the Markdown canon versioned.

**Settled 2026-08-20:** GCS *exports* are deliberately not versioned — `canon/*.pdf`,
and now `gcs/*.png`, are gitignored, because the `.gcs` is the source of truth and
`STATUS.md` records that an export can disagree with the file it came from. The folder
convention is written up in [`../README.md`](../README.md).

### I2 — The Compendium is a frozen PDF and the canon has moved past it · P1
`handouts/Sturm_Compendium.pdf` is the settled record for §1–§7, but has no source file
anywhere in the repo, so it cannot be corrected. It already contradicts current canon in
at least four places: the opening location (§7), the unnamed language (§3, §9), the
absent Reed Lord detail (§2), and the master lexicon (§4), which has since gained
Kesmen, künkhu, özyoq, otchin, suruchin, bashtut and the seven coined roots.
**Do:** transcribe it into `canon/Sturm_Compendium.md`, reconciled against the current
canon and glossed, then move the PDF to `archive/`. This is the single highest-value job
left. Est. one focused session; the two rebuilt handouts are the model.

### I3 — There is nothing in Portuguese · P3 *(was P1)*
`Sturm_Ficha_do_Jogador_ptBR.pdf` and `Turchin_Guia_do_Mestre_ptBR.pdf` were deleted
2026-08-16 and never read into any session, so those files are gone for good.
`canon/As_Facas_de_Sturm.md` replaced part of the gap and was itself **deleted by the
player 2026-08-16 as badly written** — it leaned on the order's internal doctrine instead
of on the people, and assumed a GM who had read our material. Recycle Bin only; not in git.
Its replacement is `canon/Sturm_Knives_GM.md`, English.
**Remaining, if wanted:** anything at all in pt-BR. If the knife sheet is translated again,
translate the current English one and keep the NPC-first framing.

### I4 — "Net" survives in flavour text after the skill was cut · P2
Three narrative documents list *net* among crannogman methods. The Net skill and the item
were cut in Pass 4 of the build. Now fixed in `canon/Turchin_GM_Handout.md` (says
bow-first). **Still wrong** in `handouts/Sturm_Compendium.pdf` §7. *(This entry used to
claim it was also fixed in `canon/Sturm_Player_Sheet.md`; that file does not exist — see
I10.)*
**Do:** resolved automatically by I2. No separate work.

### I5 — ~~Reputation ±5 vs ±3 never reconciled~~ — **resolved 2026-08-16. It was a units confusion.**
This said the .gcs carried Reputation at ±5 while the narrative said ±3, and that a GM
ruling was needed to pick one.

**They were never in conflict. ±5 is the point cost; ±3 is the reaction modifier.** B26–28:
Reputation costs 5 points per ±1 reaction, then multiplies by the size of the group
affected. A **small class of people is ×1/3**, so:

> 3 levels × 5 points × 1/3 = **5 points, ±3 reactions**

Both numbers were right, describing different things. No rebalancing was ever required and
the 200 is untouched.

**The real bug, which this entry had been hiding.** The file had `People Affected: Almost
everyone (×1)` at **level 1** — which costs the same ±5 but delivers only **±1 reaction**.
Every narrative document promising ±3 was overstating the character by two points of
reaction in both directions. Corrected to 3 levels at ×1/3.

**As modelled now:**

| | Reaction | Group | Points |
|---|---|---|---|
| Good Reputation | **+3** | the Turchin, and throughout the Neck | +5 |
| Bad Reputation | **−3** | the southern North, the northern riverlands and the Vale | −5 |

Net **0**, which is what `mechanics/Sturm_GURPS_Character_Sheet_v2.pdf` means by
*Reputation (multifaceted) [0]* — B28 explicitly allows one reputation to give different
modifiers to non-overlapping groups, and its Green Dragon example is this exact shape.

**Note for play, unchanged:** Oldcastle is south of the Neck, so the −3 is the live one and
the +3 does nothing there.

**Applied to the .gcs 2026-08-16.** Both traits now read 3 levels with *People Affected:
Small class of people* (×1/3), ±5 points, ±3 reactions. Backup of the prior state is
`Stürm.gcs.bak11`.

### I6 — ~~25 points of lore are unpaid-for~~ — **CLOSED. The entry was wrong.** · resolved 2026-08-16
This said `canon/Yak.md` described greensight and dream-warging that the 200-point build
did not have, and that the sheet must never be "fixed" to match the lore.

**It was false, and it had been false since it was written.** The v2 sheet's own
**ADVANTAGES — 35 POINTS** block lists **Animal Companion (raven) [5] · Warg Dreams [5] ·
Green Sight [15]**, and the .gcs carries all three. The lore was never unpaid-for; the
documentation just never recorded the purchase. The 35-point advantage subtotal *is* those
three plus Clerical Investment [5] and Religious Rank 1 [5], with Reputation at [0].

**Why this mattered.** The error was one instruction away from cutting 25 legal points off
the sheet to "restore" a 200 the build already had. Corrected in `STATUS.md` constraint 6
and in the upgrade road, which had also been listing all five supernatural rungs as
unpurchased.

**Still genuinely unbought:** Warg [15] and Skinchanger [20]. `Yak.md` §8 remains the
accounting for those.

### I7 — The master lexicon exists in three places · P2
`The_Yol.md` §12 is the current full list. `handouts/Sturm_Compendium.pdf` §4 is the old
one. `Yak.md` §7 introduces künkhu and özyoq separately.
**Do:** after I2, make `canon/Sturm_Compendium.md` §4 the single authority and have
`The_Yol.md` §12 point at it rather than duplicate it. Until then, **`The_Yol.md` §12
wins.**

### I8 — Stürm / Sturm spelling is inconsistent · P3
Filenames use `Sturm`; body text uses `Stürm`. The Compendium §9 called this cosmetic and
left it. It is still cosmetic and still inconsistent.
**Do:** pick one for prose (recommend keeping **Stürm**, since the umlaut is doing
characterisation work) and leave filenames ASCII. Ten minutes, any time.

### I9 — The art folder has no index · P3
Three PNGs — `bosbash.png`, `sturm_masked.png`, `sturm_unmasked.png` — with no note of
what they depict, who made them, or whether they are canon-accurate. The mask is
described as *cracked across the left orbit*; nobody has checked whether the art agrees.
**Do:** a four-line `art/README.md`. Verify the crack.

### I10 — There is no player-facing document · P1
`Sturm_Player_Sheet.pdf` was deleted 2026-08-16 and, unlike the GM handout, was **never
reconstructed**. Both `STATUS.md` and I4 asserted that `canon/Sturm_Player_Sheet.md`
existed and was authoritative; it has never existed. Corrected in both places 2026-08-16.

The practical consequence: **everything currently in `canon/` is written for the GM.**
`Sturm_Knives_GM.md` is explicitly a GM sheet, the Handout is GM-facing, and `The_Yol.md`,
`Yak.md` and `The_Grey_Water.md` all carry GM-only material —
`Yak.md` in particular answers *"is Stürm being touched, or being closed?"*, which is one
of the deferred questions the player must not be handed.

**Do:** write `canon/Sturm_Player_Sheet.md` — who he is, what binds him, what he can do,
the eight Kesmen phrases, and the combat numbers from `STATUS.md`. **Carefully:** it is the
one document in the folder that must be readable by someone who is not allowed to know
everything. Blocked on the sheet reconciliation (I11), since the combat numbers must be
correct before they are handed to a player.

### I11 — The .gcs was mid-edit and totalled 198 · **fixed 2026-08-16**
`C:\GOTProject\gcs\Stürm.gcs` had been hand-edited and left half-finished. It spent **198**
while declaring 200. Reconciled against `mechanics/Sturm_GURPS_Character_Sheet_v2.pdf`,
which is the last complete self-consistent 200-point statement of the build.

| Was | Now | Note |
|---|---|---|
| Spear [16] at DX+4 | **[8] at 14** | Pass 1 settled on 14 and recorded why; the 16 had no decision behind it |
| **Surgery absent** | **[8] at 14** | `STATUS.md` constraint 1 calls it untouchable core. Restored from the Master Library |
| **Observation absent** | **[2] at 15** | Named in constraint 1's defended list. Restored |
| Both Targeted Attacks unresolved | **fixed** | Neither had a `default` block; the bow one also had `difficulty: "h"` with no attribute. Both now default to their parent skill at −3 |
| Language: **Turchin** | **Kesmen** | Turchin are the people; Kesmen (cut-lines) is the language — `The_Yol.md` §12 |
| Title "41st Yargachi**m**" | **Yargachin** | 15 canon occurrences, zero of the m-form |
| 5 equipment weights null | **set** | buckler 2 · spear 4 · bow 2.25 · knife 1 · yarqap 1, per the v2 sheet's KIT block |
| Two empty notes | **removed** | |

**Result: attributes 140 + traits −15 + skills 75 = 200, across 21 skill entries** —
exactly what `STATUS.md` documents.

**Corrections to an earlier version of this entry.** It claimed `@Type@ Rank` and
`Duty (@Duty@)` were unreplaced placeholders. **They are not broken** — both carry proper
`replacements` blocks (`{"Type": "Religious"}`, `{"Duty": "the Yarga"}`), which is the
correct GCS template idiom described in `STATUS.md`'s own working notes. They render as
*Religious Rank* and *Duty (the Yarga)*. Left untouched.

**~~Still open: the technique levels.~~ Root cause found and fixed 2026-08-17.** This entry
claimed both Targeted Attacks had been given a `default` block on 2026-08-16. **They had
not** — the file contained neither `default` nor `limit` for either one, which is why the
00:44 export printed them with no skill level at all (`Targeted Attack (Bow/ - - 4`).

**Why they were broken:** both rows had been copied from the Master Library's *container*
row `SgcglEHZkhUValLIV` ("Targeted Attack", a folder with nine children and no mechanics)
instead of the leaf `q9-hbfNEGLwZ9u-f9`, *Targeted Attack (@Skill@ @Attack@/Vitals)*. A
container has no default and no limit, so there was nothing for GCS to resolve.

**Fixed:** both rebuilt on the leaf template with `default: {skill, −3}`, `limit: -1`,
`difficulty: h`, `points: 4`, and `replacements` of `{Skill: Bow, Attack: Shot}` and
`{Skill: Spear, Attack: Thrust}`. Local ids and notes preserved; still 4 points each; total
still 200. Backup `Stürm.gcs.bak13`.

**Expected on next open: both at 14.** Default is parent−3 = 11, and a Hard technique gets
+3 for 4 points. Note `limit: -1` would cap them at 13 if `limited` were true; it is not,
which is the deliberate reading recorded in `STATUS.md`. Surgery 14 and Observation 15 both
resolved correctly in the 00:44 export, so only the techniques were ever affected. Surgery
may still raise a prerequisite warning — it wants First Aid or Physician and he has neither;
the −5 is bought off via Esoteric Medicine (Menkhu) at 12+, which is a ruling, not a
GCS-enforceable prereq.

---

## EXPANSIONS

### E1 — The vigil, and the ten-day duty · P1, and it is next
The new premise gives Stürm one job with real shape: attendant to the Locke heir, ten days,
culminating in a dusk-to-dawn silence at a heart tree where neither may speak. `The_Yol.md`
§2 sets it up. Nothing details it.
**Do:** a short `canon/The_Vigil.md` — what a Turchin priest actually *does* through a
northern rite he does not believe in, hour by hour; what Qanbash (blood-head) drilled into
him on the road; what he is permitted to do if the boy breaks silence; and what he does with
ten hours of forced quiet and a doctrine telling him quiet is the end of the world. **Ours,
entirely** — it is his duty, not the Locke family's business.

### E2 — What the Yarga sells, and to whom · P2
`The_Yol.md` §2 establishes that the order has sold northern officiation for generations and
never examined it. That is a large piece of institutional history invented in one paragraph.
**Do:** work it out properly. How often, for what fee, negotiated by whom (Ashköl, on this
evidence), how far south they will travel, which rites they will and will not perform, and
what the grove tells itself about it. This is core Yarga material and squarely ours.

### E3 — Stat blocks for the things that get opened · P2
The kölbos (water-bull — a lizard-lion) is the animal a Menkhu must open alone to earn his
grade, and it has no GURPS stats. Nor does the aurochs, which is the whole calendar. Nor
do the suruchin (dog-wolf herd dogs), which are nine live NPCs in the column.
**Do:** three blocks. The kölbos matters most — a Kölyarga (the-bog-opening) is a
plausible scene and there is nothing to roll against.

### E4 — Almash and Surubash as playable NPCs · P2
`Yak.md` §7 defines them narratively and gives a one-line mechanical sketch (Almash: Green
Sight [15]. Surubash: Animal Companion (Hound) [5] + Warg [15]). Neither has a stat block,
and Surubash may need to warg Qara on-screen.
**Do:** two short blocks. Keep them deliberately narrow — each outranks Stürm on one axis
only.

### E5 — A session log · **started 2026-08-20** · P2
`canon/PLAY_LOG.md` now exists, with Session 1 logged: the failed day-long hunt, the
weirwood full of unopened dead crows, the bloodied hunting lodge, and Surubash's hand
coming back on a dog's chain in place of Surubash. Keep appending one dated section per
session — what happened, what got contradicted, what the table invented. Surubash's fate
is now an open question at the same level as the four deferred questions at the bottom of
this file; do not resolve it in any other canon file ahead of the table.

### E6 — The road home as a physical tracker · P3 *(rewritten 2026-08-17)*
~~The wound clock.~~ There is no wound. `The_Yol.md` §1 now sets the schedule that
replaced it: day 20 play opens, day 22 arrival, day 26 the rite, day 32 camp breaks, **~day
42 the grove and the pit**. It is the campaign's central timer and it lives in a table
nobody will look at mid-session.
**Do:** a one-page printable — day count, the four thresholds, and a box for the turf
sacks, which dry on their own schedule and are the retinue's second clock. **Put the
countdown to day 42 on it in large type**; the pressure of this premise is entirely in the
number of mornings left, and it only works if it is visible.

### E7 — Kesmen phrasebook, second edition · P3
The player sheet has eight phrases. Play will need more: how to greet a lord, how to
refuse, how to say *the herd is thin*, what a Tutchin says when he takes weight. The
grammar in the Compendium §3 supports far more than has been built on it.
**Do:** twenty to thirty phrases, glossed, on one page. Low effort, high table value.

### E8 — The Turchin at a lord's table, as a repeatable problem · P3
Ten days of the first yasakh (that-which-is-forbidden) performed in public, at a shared
fire, in front of armed strangers. Qapchin (vessel-worker) works ahead; it still takes forty
minutes a meal. The venison will be divided by a huntsman, not by ulush (share / standing /
worth), and it will offend everyone quietly.
**Do:** a page of table friction that can be reached for in any session — what southerners
ask, what Ashköl (food-water) tells them instead, and what Bolush (enough-share) mutters when
he hears the translation.

---

## HANDED TO THE GM — do not develop

Kept here so nothing is silently forgotten, and so the list can be given over whole.

- **House Locke — the GM has now supplied a roster.** Lord **Jory**, his heir **Servan**
  (turning twenty, good with a bow), and the whole of Oldcastle, Silent Keep, Loudwind,
  Bitesmouth and Rendel are written up in `reference/Oldcastle_GM_Roster.md`. That file is
  the GM's and is **reference only — do not develop it.** Still theirs: the huntsman, the
  kennelmaster, and why a Reed Lord was invited to a birthday.
  *(Our canon called these two "Joryh" and "Harlon" until 2026-08-16. Both were wrong.
  Take names from the roster, never from memory.)*
- **The seven Andal warlords** and the Sevenstar title — a crown that falls to whichever
  warlord the other six acknowledge first, and therefore an empty chair by design.
- **The Boltons**, flagged in two documents as a mirror to the Yarga: a rival priesthood of
  cutting, mutual instant recognition, neither side enjoying it. Whether they appear at all
  is not ours to decide.
- **Winterfell**, Theon Stark's plans, and what he knows of Turchin doctrine.
- **The Grey Water's household**, succession, and dealings with Winterfell — see
  `The_Grey_Water.md` §7.

---

## The three deferred questions — leave them

Both handouts carry these deliberately unanswered. They are not backlog items and should
not be resolved to tidy the folder:

1. Is Umakh (the-Mother) alive in the Tamarokh, or has nobody heard her in forty years?
2. Does Stürm know what is buried among the roots?
3. Does Theon Stark have any idea that Turchin doctrine names him, personally, as a form
   of the apocalypse?

A fourth has joined them, from `Yak.md` §5: **is Stürm being touched, or being closed?**
Both readings are fully supported. Do not settle it early.
