# Project guide — GURPS campaign in Westeros

A jargon-free guide for whoever is going to *use* this repository — not for whoever is going to program it.

This repository brings together the two sides of a **GURPS 4th Edition** campaign set in the *A Song of Ice and Fire* universe: the campaign material itself (character sheets, canon) and a lookup tool that Claude uses to answer rules questions with the source cited.

---

## What's in this repository

| Folder / file | What it is |
|---|---|
| [`characters/`](characters/README.md) | Sheets, canon, and history of the characters played — has its own guide in the folder |
| `gcs/` | The character sheets (`.gcs`), opened with the GCS program |
| `rules/` | House-rule summaries (combat flowchart, etc.) |
| `pdf/`, `corpus/`, `index/`, `gurps_mcp.py` | The indexed GURPS books and the server for the `gurps-rules` tool described below |

The rest of this guide is about the lookup tool. For the campaign side (characters, canon, sheets), see [`characters/README.md`](characters/README.md). For technical details on how the rules index was built, see [`DATABASE.md`](DATABASE.md).

---

## What the `gurps-rules` tool is, in 30 seconds

Claude (the chat assistant) has been connected to one **specialized consultant**: a closed library holding the GURPS 4th Edition books that are already on the computer, indexed and ready for search.

In practice this means:

- You **talk normally, in English**. There's no command to type.
- Claude decides on its own when to consult the tool and goes and fetches the answer from there.
- The answer comes **with a source**: the book's name and the printed page number, so you can check it against the real book.
- None of this depends on the internet or sends your conversation anywhere. It's all local, on the computer.

The difference between asking with this tool versus asking "off the top of the head" is the same as the difference between a librarian who walks over to the shelf to fetch the book and a friend who answers from memory. The former is wrong far less often — and when they are, you can check.

---

## `gurps-rules` — the GURPS rules

**What's inside:** 25 GURPS 4th Edition books, 1,946 printed pages.

The lines covered are:

- **Basic Set** — both volumes (*Characters* and *Campaigns*)
- **Martial Arts** and its supplements
- **Low-Tech** and its supplements
- **Thaumatology** and its supplements
- **Social Engineering** and its supplements

**What's NOT inside** (important): *Magic*, *Powers*, *Ultra-Tech*, *High-Tech*, *Bio-Tech*, *Fantasy*, *Horror*, *Space*, *Traveller*, and every other line. A question about magic can only be answered from chapter 5 of *Basic Set: Characters* and from the *Thaumatology* books.

**Questions that work well:**

> What are the stats of a broadsword?

> Can I attack twice in the same turn?

> What happens when my character gets stunned?

> What's on page B273?

Three things it does in a special way:

- **Weapon by name** — asking for "the broadsword's stats" goes straight to the table, with no chance of getting text that only *mentions* the weapon. It shows every printing of the book where that weapon appears.
- **Page by number** — when a book says "see p. B273," you can ask for the whole page. The "B" stands for the *Basic Set*, which is two volumes: up to 336 is *Characters*, from 337 on is *Campaigns*. It resolves that on its own.
- **Checking coverage** — you can ask "is this even in the collection?" before accepting a "couldn't find it."

---

## How to ask well

A few rules, but they help a lot:

**1. Talk normally.** A full sentence, the way you'd ask a person. There's no secret syntax.

**2. Say the technical term if you know it.** "How much damage does an axe do?" is a good question. "Axe, cutting damage, weapon table" is a *better* one, because that's how it's written in the book.

**3. Ask for the source when the answer matters.** "Which book and page did this come from?" — and check it against the physical book if it's a rule that's going to decide something at the table.

**4. Be suspicious of an answer that came from the wrong book.** This is the most important part of the whole guide:

> A search **always** returns something. It returns the closest match it can find, even when the right answer simply isn't in the collection.

In other words: a question that's impossible to answer produces text that's confident, well-written, and wrong. The warning sign is the **name of the book cited**. If you asked about magic and the answer cites *Martial Arts*, it probably found nothing and brought back the nearest neighbor instead. In those cases, ask: "check whether this is actually in the collection."

**5. Page numbers are the ones printed in the book**, the number at the bottom of the page — not the PDF file's page count, which is usually different because of the cover and table of contents.

---

## What not to expect

- It **doesn't play for you** and doesn't replace the GM at the table. It finds the rule; the decision is still yours.
- It **doesn't know anything outside the books listed** above. Not other editions, not other games, not your campaign itself (characters, canon, history — that's in [`characters/`](characters/README.md), not indexed here).
- It makes mistakes. Fewer than an answer from memory, but it does — which is why every answer comes with a source. The source exists to be checked.

---

## If something stops working

Don't try to fix it. That's an installation problem, not a usage one. The symptom is usually Claude saying it doesn't have access to the tool, or simply answering from memory without citing any book. Just let whoever installed it know.
