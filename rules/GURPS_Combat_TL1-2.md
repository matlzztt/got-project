# GURPS combat at TL 1–2 — the table guide

**Scope:** GURPS 4e combat as this campaign runs it — Bronze Age Westeros, TL 1–2, no gunpowder, no steel plate, no magic that shortens a fight. Every rule here is in the Basic Set unless marked otherwise. Citations are book and **printed page**: `B` = *Basic Set* (up to 336 is *Characters*, 337+ is *Campaigns*), `LT` = *Low-Tech*, `MA` = *Martial Arts*.

**Companion document:** [`Combat_Flowchart.md`](Combat_Flowchart.md) — the same procedure as diagrams, for use at the table. This file explains; that one is what you actually look at mid-fight.

---

## 0. What the tech level actually changes

GURPS combat is the same engine at every TL. What TL 1–2 changes is which numbers are reachable, and that changes the shape of a fight completely.

**Armour is thin and heavy.** The best torso protection available is scale at DR 4–5 for 28–40 lbs (LT110), or, at TL2, mail at DR 3–5 flexible (LT111). Most men in a fight are wearing padded cloth (DR 1), medium leather (DR 2), or nothing. Compare TL4 plate at DR 6–9 (LT111). **Nobody is arrow-proof and nobody is spear-proof.**

**Damage is small and comes from ST, not from the weapon.** A ST 10 man thrusts for 1d-2 and swings for 1d. The weapon adds +1 to +5. Against DR 2–4 that means most blows do nothing at all, and the ones that land do 2–6 points. A 10 HP man is not killed by an average hit; he is killed by a hit to somewhere that multiplies.

**So wounding modifiers and hit location decide fights, not damage dice.** Impaling is ×2. Cutting is ×1.5. Vitals turns impaling into ×3. Neck turns cutting into ×2 (B399). A 1d+1 arrow to the torso is a scratch; the same arrow in the vitals is a corpse.

**Defence is cheap and universal.** Everyone dodges, most parry, many block. A competent fighter defends at 9–11 and can add +2 for All-Out Defense or +3 for a retreat. This is the central fact of low-TL combat: **you rarely beat a ready opponent by rolling well. You beat him by attacking when he cannot defend** — from surprise, from range, from a flank, after a feint, or with more men than he has defences.

**Medicine is First Aid and prayer.** A major wound is a plot event, not a speed bump. See §12.

**Practical consequence for this table:** ambush, ground, numbers, and poison outrank swordsmanship. Which is exactly how the crannogmen and the Turchin *(those-whose-work-is-the-aurochs)* already fight.

---

## 1. The second

Combat runs in **one-second turns**. Each active character acts once per second, in descending order of **Basic Speed**. The order is fixed at the start of the fight and does not change. Ties go to higher DX, then to a die roll (B362–363).

A character who has not yet acted — including everyone at the instant a fight starts — counts as having taken **Do Nothing**, which means they can still defend, but at no bonus (B363).

**"Your turn"** runs from when you pick a maneuver until your next chance to pick one. Your maneuver stays in effect the whole time, which is why an All-Out Attack leaves you defenceless against everyone who acts after you.

**Surprise and initiative** are resolved before the first second: see B393. In an ambush, the ambushers get a free turn or several. This is the single most powerful thing in the low-TL toolbox — see §10.

---

## 2. Maneuvers — the twelve choices

Each turn you pick exactly one (B364–366).

| Maneuver | What it does | Movement | Active defence |
|---|---|---|---|
| **Do Nothing** | Nothing. Roll to recover from stun at end of turn. | None | Any (−4 if stunned) |
| **Move** | Move up to full Move. | Full | Any |
| **Change Posture** | Stand/kneel/crawl/prone/sit. | None | Any |
| **Aim** | Full turn. Adds weapon Acc (+more for extra seconds) to your next shot at that target. | Step | Any, but you lose the aim |
| **Evaluate** | +1 (cumulative to +3) to your next melee attack on that foe. | Step | Any |
| **Attack** | One melee or ranged attack. | Step | Any |
| **Feint** | Quick Contest to strip your foe's defence next turn. | Step | Any |
| **All-Out Attack** | Attack with no defence at all. Four melee options; two ranged. | Half Move forward | **None** |
| **Move and Attack** | Move full, attack badly (−4 melee, skill capped at 9; −2 or Bulk ranged). | Full | Dodge or block only, no retreat |
| **All-Out Defense** | +2 to one defence, or two different defences against the same attack. | Half Move (Increased Dodge) or step | Any, improved |
| **Ready** | Draw, nock, reload, pick up, change grip, open a door. | Step | Any |
| **Wait** | Pre-declare a trigger and a response; interrupt someone else's turn. | Per triggered maneuver | Any |

**All-Out Attack melee options** (B365): *Determined* +4 to hit · *Strong* +2 damage or +1/die · *Double* two attacks · *Feint* feint then attack.

**All-Out Attack ranged options**: *Determined* +1 to hit · *Suppression Fire* (irrelevant at this TL — needs RoF 5+).

**All-Out Defense options** (B366): *Increased Defense* +2 to one defence · *Double Defense* try a second, different defence if the first fails.

**Wait** is badly underused and is very strong at this TL. The **stop thrust** (B366) — brace a ready thrusting weapon, convert to an attack against anyone who closes — adds **+1 thrust damage per two full yards the attacker moved**, and you strike first if your reach is longer. A braced spear against a charging man is the most damage anyone at TL 1 will do in one second.

---

## 3. Attack options inside a maneuver

These are choices you declare *before rolling*, on top of the maneuver.

| Option | Effect | Cite |
|---|---|---|
| **Deceptive Attack** | −2 to your skill per −1 to his defence. Final skill may not drop below 10. | B369 |
| **Rapid Strike** | Two attacks in one Attack maneuver, both at −6. | B370 |
| **Dual-Weapon Attack** | Two weapons, −4 primary / −8 off hand. | B547 |
| **Targeted attack (hit location)** | Attack a specific location at its penalty. See §8. | B398 |
| **Telegraphic Attack** *(MA113)* | +4 to hit, +2 to his defence. | MA113 |
| **Committed Attack** *(MA99)* | *Determined* +2 to hit, or *Strong* +2 damage. You cannot parry with the attacking hand, cannot retreat, and every other defence is at −2. | MA99–100 |
| **Defensive Attack** *(MA100)* | −2 damage (or −1/die, whichever is worse), and +1 to one Parry or Block of your choice. | MA100 |

**House note:** Telegraphic, Committed, and Defensive Attack are *Martial Arts* options. They are excellent at this TL — Telegraphic Attack in particular is how an unskilled levy hits a man who is already busy defending against three other people. Confirm with the GM before assuming they are on.

**Countering feints** (MA100, optional): if you are taking **Evaluate** when a foe feints or makes a Deceptive Attack against you, your accumulated Evaluate bonus cancels that penalty point for point (never to a net bonus). Evaluate stops being purely offensive, which makes it worth taking.

**Extra Effort in Combat** (B357, optional): 1 FP for *Feverish Defense* (+2 to a defence), *Mighty Blows* (All-Out Attack (Strong) damage without dropping your defence), or *Flurry of Blows* (halve the Rapid Strike penalty). Critical failure while using it costs 1 HP in the limb. This is the one lever that lets a tired man buy one more good second, and FP matters more at low TL than anywhere else.

---

## 4. Making a melee attack

1. **Base skill** with that weapon.
2. **Apply modifiers** — maneuver, posture, hit location, visibility, footing, deceptive attack. Full list at **B547**.
3. **Roll 3d.** Equal to or under effective skill is a hit. **3 or 4 is always a critical hit**; 5 is critical at effective skill 15+, 6 at effective skill 16+. **17 and 18 always miss** — 18 is always a critical miss, 17 is a critical miss unless your effective skill is 16 or better, and any roll 10 or more over your effective skill is a critical miss too (B347).
4. **Critical hit:** the target gets **no defence roll**. Roll on the Critical Hit Table (B556) — or the Critical Head Blow Table for skull/face hits (B399).
5. **Reach:** the weapon must reach. `C` is close combat (grappling range), `1` is one yard, `1,2` means it works at either, `*` means changing reach costs a Ready maneuver (B269). Getting *inside* a spear's reach is a real tactic and the spearman's real weakness.

**Weapons at −1 or worse to hit** (trident, shotel) and **unbalanced weapons** (`U` in the Parry column — axes, maces, most polearms) matter here: an unbalanced weapon that has attacked cannot parry until your next turn.

---

## 5. Making a ranged attack

This is the part that matters most for how this party fights.

1. **Base skill** (Bow, Thrown Weapon, Sling…).
2. **Target's Size Modifier** — 0 for a man.
3. **Range modifier** from the Size and Speed/Range Table (**B550**). Against a target moving at human speed you may ignore speed entirely and use range alone (B373).
4. **Conditional modifiers** — **B548**.

### Range penalties, the short version

| yards | 2 | 3 | 5 | 7 | 10 | 15 | 20 | 30 | 50 | 70 | 100 | 150 | 200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **modifier** | 0 | −1 | −2 | −3 | −4 | −5 | −6 | −7 | −8 | −9 | −10 | −11 | −12 |

**Read this table before you read anything else about archery.** A skill-14 archer shooting at 50 yards is rolling against 6 before he does anything clever. Aim gives Acc +3 and one more second gives +1 more — that is 10, still under half. **Realistic archery is close-range archery, or it is volley fire at a crowd.** Twenty yards from cover is the crannogman's shot, and it is the right one.

### Aim, and the cadence of a bow

- **Aim** is a full-turn maneuver. It adds the weapon's **Acc**, plus **+1 for a second second of aiming and +2 for three or more** (B364). You lose it all if you defend, and you must make a **Will roll** to keep it if you are injured while aiming.
- A bow is **RoF 1, Shots 1(2)** — after each shot it takes **two Ready maneuvers** to get another arrow nocked (B373).
- **Fast-Draw (Arrow)** (B194) — a successful roll readies the arrow **instantly and does not count as your maneuver**, so you may still attack, aim, or move that second. It removes one of the two Ready seconds; the other is still needed to nock and draw. **On a failure you ready the arrow normally and may do nothing else that turn** — a failed Fast-Draw costs you the second you were trying to save, so it is a gamble, not a freebie.

So the honest cadence, for an archer with Fast-Draw (Arrow):

| Pattern | Seconds per shot | Bonus |
|---|---|---|
| Ready, Attack | 2 | none |
| Ready, Aim, Attack | 3 | +Acc |
| Ready, Aim, Aim, Attack | 4 | +Acc +1 |
| Move to cover, Ready, Aim, Attack | 4 | +Acc, and he can't see you |

Without Fast-Draw, add one second to each line. **An archer contributes roughly one arrow every two to three seconds**, which is why archery wins the seconds *before* the melee and loses the seconds inside it.

### Thrown weapons

Range is a multiple of your ST (B355, B275). A thrown weapon travels slowly enough that the target **may block or parry it** as well as dodge — and an unarmed parry that succeeds by 5+ means he **caught** it (B373). And once thrown, it is gone: no longer ready, wherever it landed.

### Shooting into a melee

Every intervening figure is **−4** (B548). Light cover is −2, light concealment (bushes, reeds) is −2, partial darkness or fog is −1 to −9. Combined visibility penalties cap at −10. Shooting a man wrestling your friend is a good way to hit your friend — see B389, *Hitting the Wrong Target*.

---

## 6. Defending

You may attempt **one** active defence per attack (two with All-Out Defense (Double Defense)). A roll of **3 or 4 always succeeds; 17 or 18 always fails** (B374). Modifiers are at **B548**.

| Defence | Score | Notes |
|---|---|---|
| **Dodge** | Basic Speed + 3, drop fractions | Always available (unless All-Out Attacking). Halved when below 1/3 HP. |
| **Parry** | 3 + (weapon skill ÷ 2), drop fractions | Weapon must be ready. Unbalanced weapons can't parry after attacking. −1 with a knife. |
| **Block** | 3 + (Shield or Cloak skill ÷ 2) | Once per turn. Shield must be between you and the attack. |

**Shield Defense Bonus (DB) adds to all three** — Dodge, Parry, and Block — whenever the shield is between you and the attacker (B374, B548). Small shield or buckler DB 1, medium DB 2, large DB 3 (B287, LT113). **A large shield is worth more than three points of DX to a low-TL fighter,** and it is the reason shield walls exist.

### Defence options (B377)

- **Retreat** — step back one yard, once per turn, against the first attack you defend against. **+3 to Dodge, +1 to Parry or Block** (+3 to parry with Judo, Karate, or a fencing weapon). Free, and almost always correct. You cannot retreat after Move and Attack or a Committed Attack.
- **Drop prone** — +3 against ranged attacks; you are then prone, with all that costs.
- **Sacrificial Dodge** (B375) — step in front of an attack aimed at a friend.

### Penalties you will actually see

- **Stunned:** all active defences at **−4** until you recover (B374).
- **Shock does *not* penalise defences** — only DX/IQ and skills (B374, B421). On the turn after you are badly hurt, defending is cheap and attacking is expensive. All-Out Defense is usually the right answer.
- **Posture:** crouching/kneeling/sitting −2 to attack; crawling or lying −4 to attack, −3 to defend.
- **Multiple attackers:** no inherent penalty — but you only get one defence per attack, so four attackers means four separate defence rolls in one second, and one of them will come up 17.

---

## 7. Damage and injury

1. **Roll basic damage.** Thrust or swing from ST (B269 table, or B16), plus the weapon's modifier.
2. **Subtract DR.** What's left is **penetrating damage**. If nothing penetrates, see blunt trauma below.
3. **Multiply by the wounding modifier** (B379):

| Type | Modifier |
|---|---|
| Crushing (cr), piercing (pi), toxic (tox), burning (bu) | ×1 |
| Cutting (cut), large piercing (pi+) | ×1.5 |
| **Impaling (imp)**, huge piercing (pi++) | **×2** |
| Small piercing (pi−) | ×0.5 |

4. **Round down.** The result is **injury** — subtract it from HP.

**Impaling ×2 is why the spear and the bow are the weapons of this era.** A spear thrust that gets 3 past DR does 6. A sword cut that gets 3 past DR does 4.

**Blunt trauma** (B379): if a **flexible** armour (marked `*` on the tables — cloth, leather, mail) stops the attack entirely, the victim still takes 1 HP of crushing per full 5 points of cutting/crushing/piercing basic damage (per 10 for impaling). Rigid armour — scale, plate — gives no blunt trauma. This is a real argument for scale over mail at TL2.

**Knockback** (B378): only crushing and cutting cause it, based on **basic damage before DR**. Every full multiple of (target's ST − 2) knocks him back one yard; more than one yard means a DX/Acrobatics roll or fall down.

**Armour divisors** appear in parentheses — `(0.5)` means the target's DR is doubled. Stone-edged weapons and some low-tech designs carry them.

---

## 8. Hit locations

Attacking a specific location costs a penalty and buys a multiplier. At this TL, that trade is usually worth it, because unaimed torso hits mostly bounce.

| Location | To hit | Effect (B398–400) |
|---|---|---|
| **Vitals** | **−3** | Impaling and piercing ×**3**. Knockdown rolls at −5. Only imp/pi can target it. |
| **Neck** | −5 | Cutting ×2, crushing ×1.5. GM may rule a killing cut decapitates. |
| **Skull** | −7 | Extra DR 2. **×4** wounding on everything but toxic. Knockdown at −10. Critical Head Blow Table. |
| **Face** | −5 | Most helmets are open-faced — DR often does not apply at all. Knockdown at −5. Critical Head Blow Table. |
| **Groin** | −3 | Treat as torso, except human males take **double shock from crushing** (max −8) and −5 to knockdown. |
| **Torso** | 0 | The default. No penalty, no effect on damage. |
| **Arm / Leg** | −2 | **Impaling and large/huge piercing drop to ×1 here.** Injury over HP/2 cripples the limb, and injury caps at that threshold. |
| **Hand / Foot** | −4 | As arm/leg, but the crippling threshold is HP/3. |
| **Eye** | −9 | As a skull hit (×4) but without the extra DR 2, and a helmet does not cover it. Injury over HP/10 blinds it. Imp/pi only, front or sides. |

**The vitals shot is the whole game.** −3 to hit for a ×3 wounding modifier on an impaling weapon. A 1d+1 arrow averaging 4½ against DR 2 does 2½ penetrating — ×3 is 7 injury, which on a 10 HP man is a **major wound**, a knockdown roll at −5, and probably the end of him. Take the −3.

**Random hit location:** you never have to aim. Attack at no modifier, and if it lands, roll 3d on the table at **B552**.

**A limb is not a shortcut.** Impaling to an arm or a leg is only ×1 — a spear in the thigh does what a club does. Limb shots are for *disabling*, and they disable well, because any wound over HP/2 cripples. Kill shots go to the vitals, the neck, or the skull.

**Chink in armour** (B400): an impaling or piercing attack can go for a joint or a seam — **−8 for the torso, −10 for anywhere else**, *instead of* the usual location penalty, and a hit **halves DR**. So a chinked vitals shot is −10 flat, not −10 and −3. Pointless against a man in leather; occasionally the only answer to a man in scale.

**Repeated targeting:** a foe gets **+1 to defend** against a location you have already gone for (MA68, under Targeted Attack).

**Targeted Attack** (MA68) is a Hard technique that buys off **half** the location penalty, rounded up — it defaults to (skill − location penalty) and caps there. For the vitals at −3 that means a cap of skill−1, reached at 4 points: a permanent **+2** on every vitals attack. It is the correct purchase for anyone whose plan is "put it in the vitals."

---

## 9. Effects of injury

| Threshold | What happens |
|---|---|
| **Any injury** | **Shock**: −1 per HP lost (max −4) to DX, IQ, and skills based on them, next turn only. Not to defences. (B419) |
| **Injury > HP/2 in one blow** | **Major wound.** HT roll: fail = stunned and knocked down; fail by 5+ = unconscious. At −5 for vitals or face, −10 for skull. (B420) |
| **Crippling a limb** | Also counts as a major wound. Arm/leg at HP/2, hand/foot at HP/3. (B420) |
| **Below 1/3 HP** | **Reeling.** Halve Move and Dodge. (B419) |
| **0 HP or less** | HT roll at start of each turn, at −1 per full multiple of HP below 0, or fall unconscious. Do Nothing turns need no roll. (B419) |
| **−1×HP** | Immediate HT roll or die. Fail by 1–2 = mortally wounded (B423). |
| **−2×HP, −3×HP…** | Another death check at each further multiple. |
| **−5×HP** | Dead, no roll. |

**Stun recovery**: at the end of each turn, roll HT (physical stun) or IQ (mental stun) while taking Do Nothing. All defences are at −4 while stunned (B364, B374).

**Bleeding** (B420, optional): at the end of every minute after being wounded, HT roll at **−1 per 5 HP lost**. Failure costs another HP, critical failure 3, critical success stops it. A successful First Aid roll within one minute of the wound prevents it entirely (B424). Turn this rule on and low-TL fights get much deadlier *after* they end — which is realistic, and worth knowing before you turn it on.

---

## 10. The situations this campaign actually generates

**Surprise and ambush (B393).** The side that is not surprised acts; the surprised side does nothing. Total surprise can hand the ambushers several free seconds. Combat Reflexes gives +1 to the side's initiative roll, +2 if that character leads. **Everything else in this document is worth less than one good ambush.**

**Bad footing (B387, B548).** Mud, bog, shallow water: +1 movement point per hex, and the GM may impose **−2 or more to attacks**. Deeper water costs all your movement points to cross a single hex. A man in 40 lbs of scale in a bog is not fighting; he is drowning slowly. This is a weapon, and this party carries it.

**Cover and concealment (B407–408).** Light cover −2 to shoot through. Cover DR is the barrier's DR + (HP/4). If you're behind cover and only partly exposed, that's another −2 for the shooter, or he can shoot at your exposed location. Concealment (reeds, brush, mist) is −2 without stopping anything.

**Darkness and visibility (B394, B548).** Partial darkness/fog/smoke −1 to −9. Cannot see the foe: −6, or −4 if you know his location within a yard. Total darkness: −10, and adjusted skill cannot exceed 9. Night, fog, and the Neck bog are all the same modifier as far as the rules care.

**Close combat (B391).** Inside one yard, long weapons are useless: you attack at a penalty equal to the weapon's **Bulk**. Knives and fists rule here. A spearman who lets a man inside his reach has lost the exchange unless he steps back (a retreat does this for free).

**Grappling (B370–371).** Roll DX or a grappling skill; the target defends normally. Once grappled, he cannot Move, cannot use ranged attacks, and cannot Aim, Feint, Concentrate, or Wait; he's at −4 DX. Choke or pin from there. Numbers win grapples absolutely, which is how prisoners get taken.

**Mounted combat (B396).** Riding skill governs; a fall is real damage. Chariots exist at TL1 (LT137) and are shooting platforms, not battering rams.

**Poison (B437–439, LT128–130).** A **follow-up agent** on a weapon takes effect only if the attack penetrates DR — so poison rewards exactly the vitals-and-arrows game above. Preparing any dose needs a **Poisons** roll (B214).

| Poison | TL | Delivery | Effect |
|---|---|---|---|
| **Viper venom** | 0 | Follow-up on points | 1d sec delay, HT to resist; 1d toxic per wound, 1d−3 if resisted. 4 doses per snake, Animal Handling each. LT129 |
| **Curare** | 0 | Follow-up | 1 min delay, HT−6; 2d toxic per cycle ×4 regardless, failure = paralysis. LT129 |
| **Monkshood** | 0 | Follow-up or digestive | HT−3; 2d toxic ×6 cycles, and −2/−4/−6 DX as injury mounts. LT129 |
| **Belladonna** | 0 | Follow-up or digestive | 1d toxic, no resistance, ×28 cycles at 15 min. LT128 |
| **Lime powder** | 1 | Blood agent to the eyes | HT to resist; severe pain and blindness until flushed 5 minutes. LT130 |

Poison does not win the second. It wins the day after, and it turns a wound that would have healed into a man who does not march.

**Fatigue.** Extra effort, running, and heat all cost FP. Below 1/3 FP you are at half Move, Dodge, and ST (B426) — though this does not reduce ST-based damage or HP. In armour, in a bog, in summer, this arrives faster than anyone expects.

---

## 11. What you can and cannot buy at TL 1–2

### Armour — torso, representative (LT110–111, B283)

| TL | Armour | DR | Weight | Notes |
|---|---|---|---|---|
| 0 | Cloth, padded | 1\* | 6 | Flexible. The default of the poor. |
| 0 | Leather, medium | 2\* | 12 | Flexible. |
| 0 | Leather, heavy | 3 | 20 | |
| 0 | Layered cloth, heavy | 4 | 28 | |
| 1 | Layered leather, heavy | 4 | 35 | |
| 1 | **Scale, light / medium / heavy** | **3 / 4 / 5** | 16 / 28 / 40 | Rigid — no blunt trauma. The Bronze Age answer. |
| 2 | Hardened leather, heavy | 3 | 25 | |
| 2 | **Mail, light / fine / heavy** | **3\* / 4\* / 5\*** | 12 / 15 / 18 | Flexible — blunt trauma gets through. TL2. |
| 2 | Segmented plate | 3–5 | 16–32 | |

`\*` = flexible. Bronze rather than iron: **copper armour is cheap quality at full cost; bronze is available from TL1 at +3 CF** (LT108).

**Shields** (B287): light/small DB 1 · medium DB 2 · large DB 3. Buckler = a DB 1 centre-grip shield, −1 damage on a shield rush (LT113).

### Melee weapons available (LT65–70, B271–273)

| TL | Weapon | Damage | Reach | Parry | ST |
|---|---|---|---|---|---|
| 0 | Spear | thr+2 imp | 1* | 0 | 9 |
| 0 | Spear, two hands | thr+3 imp | 1,2* | 0 | 9† |
| 0 | Axe | sw+2 cut | 1 | 0U | 11 |
| 0 | Large Knife | sw−2 cut / thr imp | C,1 / C | −1 | 6 |
| 0 | Quarterstaff | sw+2 cr / thr+2 cr | 1,2 | +2 | 7† |
| 0 | Knobbed Club | sw+1 cr | 1 | 0 | 8 |
| 1 | **Shortsword** | sw cut / thr+1 imp | 1 | 0 | 8 |
| 1 | **Khopesh** | sw+1 cut / thr−2 cut (hook) | 1 | 0U | 10 |
| 1 | Long Knife | sw−1 cut / thr imp | C,1 | 0 | 7 |
| 1 | Dagger | thr−1 imp | C | −1 | 5 |
| 1 | Heavy Spear | thr+4 imp | 2,3* | 0U | 11† |
| 1 | Javelin / Short Spear | thr+1 imp | 1 | 0 | 6 |
| 1 | Great Axe | sw+4 cut | 1,2* | 0U | 12† |
| 1 | Glaive | sw+3 cut / thr+3 imp | 2,3* | 0U | 11† |
| 2 | **Broadsword** | sw+1 cut / thr+1 cr | 1 | 0 | 10 |
| 2 | Thrusting Broadsword | sw+1 cut / **thr+2 imp** | 1 | 0 | 10 |
| 2 | Mace | sw+3 cr | 1 | 0U | 12 |
| 2 | Long Spear | thr+2 imp | 2,3* | 0U | 11 |
| 2 | Pike | thr+3 imp | 4,5* | 0U | 12† |
| 2 | Falchion | sw+1 cut / thr−2 imp | 1 | 0 | 10 |
| 2 | Kukri | sw−1 cut / thr−1 imp | C,1 | 0 | 7 |

`U` = unbalanced, cannot parry on a turn it attacked. `†` = two-handed. `*` on Reach = changing reach needs a Ready.

**Not yet available:** longsword, bastard sword, greatsword, katana, warhammer, morningstar, poleaxe, halberd, rapier — all TL3+. If someone at the table wants a longsword, the answer is a **thrusting broadsword** (TL2) and it is a better weapon for the era anyway, because thr+2 **imp** beats thr+1 **cr** against armour.

### Ranged weapons available (LT76, B275)

| TL | Weapon | Damage | Acc | Range | ST | Bulk | Shots |
|---|---|---|---|---|---|---|---|
| 0 | Short Bow | thr imp | 1 | ×15/×20 | 7† | −6 | 1(2) |
| 0 | Regular Bow | thr+1 imp | 2 | ×15/×20 | 10† | −7 | 1(2) |
| 0 | Longbow | thr+2 imp | 3 | ×15/×20 | 11† | −8 | 1(2) |
| 0 | Sling | sw pi | 0 | ×6/×10 | 6 | −4 | 1(2) |
| 0 | Heavy Sling | sw+2 cr | 1 | ×3/×6 | 8† | −5 | 1(2) |
| 1 | **Reflex Bow** | **thr+3 imp** | 3 | ×20/×25 | 10† | −7 | 1(2) |
| 1 | Straight Composite Bow | thr+2 imp | 2 | ×15/×20 | 10† | −7 | 1(2) |
| 1 | Staff Sling | sw+1 pi | 1 | ×10/×15 | 7† | −6 | 1(2) |
| 1 | Dart Sling | sw imp | 1 | ×6/×10 | 6 | −4 | 1(2) |
| 2 | Crossbow | thr+4 imp | 4 | ×20/×25 | 7† | −6 | 1(4) |
| 2 | Gastraphetes | thr+5 imp | 4 | ×25/×30 | 10† | −7 | 1(8) |

Arrows are $2; a sling stone is free. Range is **×ST of the bow, not the archer** — a Reflex Bow with ST 10 reaches 200/250 yards regardless of who draws it, provided he can draw it at all. Shooting a bow whose ST exceeds yours is **−1 per point of deficit** (B548).

**The crossbow exists at TL2** and is the great equaliser: Acc 4, thr+4 imp, ST 7, and it can be handed to a farmer. It also takes **four** Ready maneuvers to span. If the GM puts crossbows in the other side's hands, that is period-legal and worth knowing before it happens.

### House calls worth settling before session 2

- **Is bronze inferior to iron in the rules, or only in the fiction?** The Basic Set does not distinguish. If you want it to bite, apply the **Cheap** weapon modifier from LT59 — **+2 to breakage odds** on a parry (B376), −0.6 CF — to bronze weapons, and leave iron at normal quality. Recommendation: **leave the numbers alone and let it be fiction.** Breakage rolls slow the table down for very little.
- **Are the *Martial Arts* attack options (Committed, Defensive, Telegraphic) in play?** Recommendation: yes. They cost nothing to learn and they make low-skill fighters interesting.
- **Bleeding (B420)?** Recommendation: on. It is the rule that makes Esoteric Medicine matter.
- **Extra Effort in Combat (B357)?** Recommendation: on.
- **Hit location — always, or only when declared?** Recommendation: declared attacks take the penalty; undeclared hits roll random location on B552. Anything else makes the vitals free.

---

## 12. After the fight

**Bandaging** (B424) takes one minute, restores **1 HP**, and — this is the part that matters — a successful First Aid roll **within one minute** of the wound means the victim loses nothing at all to bleeding. A later roll stops further loss. Get to him inside the minute.

**Treating shock** (B424): after bandaging, more time and a proper dressing. The recovery is **by tech level**, and it is brutal here:

| TL | Time | HP restored |
|---|---|---|
| **0–1** | 30 minutes | **1d−4** |
| **2–3** | 30 minutes | **1d−3** |
| 4 | 30 minutes | 1d−2 |
| 8 | 10 minutes | 1d |

At TL1, half an hour of skilled care gives back an average of **half a hit point**. Wounds do not get walked off in this campaign.

**Esoteric Medicine** (B193) is the low-tech tradition skill — it substitutes for First Aid and Physician inside its own tradition, and it is what a Menkhu *(line-knower)* actually rolls.

**Surgery** (B223) is available but savage: basic equipment is **−6 at TL1, −5 at TL2–3**, and there is no anaesthetic until mid-TL5. A Surgery-14 man is rolling against 8.

**Stabilizing a mortal wound** (B424): one Physician or Esoteric Medicine attempt per hour, at −2 if the victim is at −3×HP or worse, −4 at −4×HP; repeated attempts are at a cumulative −2.

**Bleeding** (B420, optional): at the end of **every minute**, HT roll at **−1 per 5 HP lost**. Failure costs 1 more HP, critical failure 3, critical success stops the bleeding for good.

**Natural healing** (B424): one HT roll per day of rest; success restores 1 HP. A man at −5 HP is out of the column for a week and more. **This is the real cost of a fight at TL 1**, and the reason nobody sane accepts a fair one.

**Infection** is a live threat before TL5 (B424) — and at the GM's option, in a bog, with a wound, it is more than a threat.

**Crippled limbs** (B421–422): a crippled limb recovers in about 60 days unless the injury exceeded the permanent-crippling threshold, in which case it is gone for good.

---

## 13. Worked example — Stürm, bow first

His numbers, from `gcs/Stürm.gcs`: **ST 10, DX 12, IQ 14, HT 11. HP 10, Will 14, Per 15, FP 11, Basic Speed 6.00, Move 6.** Bow-14, Spear-14, Shield (Buckler)-14, Knife-12, Fast-Draw (Arrow)-12, Fast-Draw (Spear)-12. Targeted Attack (Bow Shot/Vitals)-13 and Targeted Attack (Spear Thrust/Vitals)-13 — a Targeted Attack buys off only **half** its default penalty, rounded up (MA68), so on a −3 location the cap is skill−1, and 4 points reaches it exactly. Reflex Bow (thr+3 imp = **1d+1 imp**, Acc 3, 200/250, Bulk −7), Spear (thr+2 imp = **1d imp** one-handed, thr+3 = 1d+1 two-handed), Large Knife, parrying buckler, padded cloth (DR 1).

**Defences:** Dodge 9, Parry (spear) 10, Block (buckler) 10 — each **+1** while the buckler is between him and the attacker, so **10 / 11 / 11**.

A man in medium leather (DR 2) is walking a bank at thirty yards. Stürm is in reeds.

**Second 1 — Aim.** He has been lying in the reeds with an arrow already nocked, so nothing needs readying: Bow 14, +3 Acc. (Fast-Draw (Arrow) is what buys him the *second* shot at one Ready instead of two.)
**Second 2 — Aim again.** +1 more.
**Second 3 — Attack, targeting the vitals.** Targeted Attack (Bow Shot/Vitals) 13, +3 Acc, +1 extra aim, −7 for thirty yards. **Effective 10.** (Without the technique it would be Bow 14, −3 for the vitals, same trimmings: 8. The four points are worth +2 on every vitals shot he ever takes.) Shooting *out of* concealment costs him nothing; it is the target's concealment that penalises a shooter, not the shooter's own.

If the man genuinely has not seen him, he gets **no active defence at all** — a defence is a deliberate response to an attack you are aware of (B374, B393).

If it hits: 1d+1 = say 5, minus DR 2 = 3 penetrating, **×3 for impaling to the vitals = 9 injury**. Against a 10 HP man that is a **major wound**, a knockdown roll at **−5**, reeling at once, and shock −4 on the turn after. One arrow. That is the whole doctrine.

**And then the melee arrives, and the arithmetic reverses.** Inside one yard he is at Bulk −7 with the bow, so the bow goes and the spear comes up — one Ready maneuver, or a **Fast-Draw (Spear)** roll at 12 to make it free. Spear-14, one-handed with the buckler, Parry 11, Block 11, and a **stop thrust on a Wait** against anyone who charges him. He does not win a stand-up fight against a man in scale. He was never supposed to be in one.

---

## 14. Page index

| Topic | Where |
|---|---|
| Turn sequence, active characters | B362–363 |
| Maneuvers, all twelve | B364–366 |
| Melee attacks, Deceptive Attack, Rapid Strike | B369–372 |
| Grappling, slam, shove | B370–372 |
| Ranged attacks, Aim, reloading | B372–373 |
| Defending; Dodge, Block, Parry | B374–377 |
| Retreat, drop prone, other defence options | B377 |
| Damage, DR, knockback, blunt trauma | B377–379 |
| Wounding modifiers | B379 |
| Shock, major wounds, stunning | B380–381, B419–421 |
| Readying weapons | B382 |
| Movement, bad footing, obstacles | B367–368, B387 |
| Surprise and initiative | B393 |
| Visibility and darkness | B394 |
| Mounted combat | B396 |
| Hit location | B398–400 |
| Close combat | B391 |
| Cover | B407–408 |
| Injury, HP thresholds, death | B419–423 |
| First aid, healing, mortal wounds | B424 |
| Poison rules | B437–439 |
| Melee attack modifiers (table) | B547 |
| Ranged and active defence modifiers (tables) | B548 |
| Size and Speed/Range Table | B550 |
| Hit location tables | B552–554 |
| Critical hit / miss tables | B556 |
| Extra Effort in Combat | B357 |
| Fast-Draw skill | B194 |
| Esoteric Medicine skill | B193 |
| Weapon quality modifiers (Cheap, Fine, Balanced) | LT59 |
| Melee weapon tables by TL | LT64–71 |
| Missile weapon tables by TL | LT76 |
| Bronze and copper armour | LT108 |
| Armour tables by TL | LT110–112 |
| Shields, DB, grips | LT113–115 |
| Poisons, TL0–1 | LT128–130 |
| Committed and Defensive Attack | MA99–100 |
| Telegraphic Attack | MA113 |
| Targeted Attack technique | MA68 |
| Extra effort, Feverish Defense | MA131–132 |
