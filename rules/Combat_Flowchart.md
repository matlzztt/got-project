# Combat flowchart — one second, start to finish

**Table-side companion to [`GURPS_Combat_TL1-2.md`](GURPS_Combat_TL1-2.md).** Four charts, in the order you need them: pick a maneuver, resolve the attack, defend, apply damage. Then the modifier cards, which are the only numbers you should ever have to look up mid-fight.

---

## A · Your turn — picking a maneuver

```mermaid
flowchart TD
    START["Your turn begins"] --> STUN{"Stunned, or recovering?"}
    STUN -->|Yes| DN["Do Nothing<br/>Roll HT at end of turn to recover<br/>All defences at −4 meanwhile"]
    STUN -->|No| WANT{"Attack this second?"}

    WANT -->|No| NOATK{"Then what?"}
    NOATK --> DEF["All-Out Defense<br/>+2 to one defence, OR<br/>two different defences"]
    NOATK --> MOVE["Move<br/>full Move, no action"]
    NOATK --> RDY["Ready<br/>nock, draw, reload,<br/>change grip, pick up"]
    NOATK --> WAIT["Wait<br/>declare a trigger and a response<br/>Stop thrust: brace a spear, and add<br/>+1 thrust damage per 2 yds he closed"]
    NOATK --> SETUP["Set up next second"]
    SETUP --> AIM["Aim — ranged<br/>+Acc, then +1 at 2 sec, +2 at 3+ sec<br/>Lost if you defend, or fail Will when hurt"]
    SETUP --> EVAL["Evaluate — melee<br/>+1 per turn, max +3"]
    SETUP --> FEINT["Feint — melee<br/>Quick Contest; your margin comes off<br/>his defence against your next attack"]

    WANT -->|Yes| REACH{"In reach from here?"}
    REACH -->|No| MA["Move and Attack<br/>−4 melee and skill capped at 9<br/>−2 or Bulk ranged<br/>Dodge or block only, no retreat"]
    REACH -->|Yes| RISK{"Can you afford to be hit<br/>by everyone who acts<br/>before your next turn?"}
    RISK -->|No| ATK["Attack<br/>step, then one attack<br/>All defences stay available"]
    RISK -->|Yes| AOA["All-Out Attack<br/>NO defence until your next turn<br/>Determined +4 to hit · Strong +2 damage<br/>Double two attacks · Feint then attack"]

    ATK --> OPTS["Now layer the options"]
    MA --> OPTS
    AOA --> OPTS
    OPTS --> OP1["Deceptive: −2 skill per −1 to his defence<br/>never below skill 10"]
    OPTS --> OP2["Hit location: vitals −3, neck −5,<br/>face −5, skull −7, arm or leg −2"]
    OPTS --> OP3["Rapid Strike: two attacks, both at −6"]
    OPTS --> OP4["Extra Effort, 1 FP:<br/>Mighty Blow, or Flurry of Blows"]
    OP1 --> GOB["→ Chart B"]
    OP2 --> GOB
    OP3 --> GOB
    OP4 --> GOB
```

**The decision that actually matters is the third one.** All-Out Attack is not a damage option, it is a bet that nobody else gets a turn before you do. At TL 1–2, with everyone defending at 9–11, that bet is usually wrong — and usually right against a man who is already stunned, prone, or unaware.

---

## B · Resolving your attack

```mermaid
flowchart TD
    B0["Effective skill =<br/>base skill + every modifier"] --> KIND{"Melee or ranged?"}

    KIND -->|Melee| MEL["Modifiers at B547<br/>Evaluate +1 to +3<br/>A feint comes off HIS defence, not your skill<br/>Posture, footing, darkness<br/>Deceptive Attack, hit location"]
    KIND -->|Ranged| RNG["Modifiers at B548<br/>+Acc if you Aimed<br/>−range, from the card below<br/>−4 per figure in the way<br/>−2 light cover, −2 concealment<br/>−1 per point your ST is under the bow's ST"]

    MEL --> ROLL["Roll 3d"]
    RNG --> ROLL

    ROLL --> CRIT{"3 or 4, or a critical<br/>for your skill level?"}
    CRIT -->|Yes| CH["CRITICAL HIT<br/>He gets no defence roll at all<br/>Roll on B556<br/>Skull or face: head table, B399"]
    CRIT -->|No| CMISS{"17 or 18?"}
    CMISS -->|Yes| CM["CRITICAL MISS — B556<br/>Weapon dropped, broken,<br/>or you hit a friend"]
    CMISS -->|No| HIT{"Roll at or under<br/>effective skill?"}
    HIT -->|No| NOTHING["Miss. The turn passes."]
    HIT -->|Yes| AWARE{"Does he know the<br/>attack is coming?"}
    AWARE -->|No| NODEF["Ambushed, from behind, asleep:<br/>no active defence at all"]
    AWARE -->|Yes| GOC["→ Chart C"]
    CH --> GOD["→ Chart D"]
    NODEF --> GOD
```

---

## C · He defends

```mermaid
flowchart TD
    C0["He gets ONE defence.<br/>Two only with All-Out Defense,<br/>Double Defense."] --> WHICH{"Which is highest,<br/>and legal?"}

    WHICH --> DODGE["DODGE = Basic Speed + 3<br/>Always legal<br/>Halved below 1/3 HP"]
    WHICH --> PARRY["PARRY = 3 + skill ÷ 2<br/>Weapon must be ready<br/>An unbalanced weapon that already<br/>attacked this turn cannot parry<br/>−1 with a knife"]
    WHICH --> BLOCK["BLOCK = 3 + Shield skill ÷ 2<br/>Once per turn<br/>Shield must face the attack"]

    DODGE --> DBONUS["+ shield DB<br/>1 buckler or small, 2 medium, 3 large<br/>It adds to ALL THREE defences"]
    PARRY --> DBONUS
    BLOCK --> DBONUS

    DBONUS --> OPT{"Any defence option?"}
    OPT --> RET["RETREAT — one step back<br/>Once per turn, first defence only<br/>+3 Dodge, +1 Parry or Block<br/>Not after Move and Attack"]
    OPT --> PRONE["DROP PRONE<br/>+3 against ranged attacks"]
    OPT --> FEV["FEVERISH DEFENSE, 1 FP<br/>+2, optional rule"]
    OPT --> PLAIN["None"]

    RET --> PENS["Then subtract:<br/>stunned −4<br/>prone or crawling −3<br/>his own maneuver was All-Out Attack:<br/>NO DEFENCE AT ALL<br/>Shock does NOT apply here"]
    PRONE --> PENS
    FEV --> PENS
    PLAIN --> PENS

    PENS --> DROLL{"Roll 3d<br/>3 or 4 always succeeds<br/>17 or 18 always fails"}
    DROLL -->|Success| SAFE["Attack avoided. Nothing happens."]
    DROLL -->|Failure| GOD2["→ Chart D"]
```

**The retreat is free and almost nobody remembers it.** +3 to Dodge, once per turn, for a single step backward. If you take one thing from this page, take that.

---

## D · Damage, and what it does to him

```mermaid
flowchart TD
    D0["Roll basic damage:<br/>thrust or swing from ST,<br/>plus the weapon's modifier"] --> SUBDR["Subtract his DR<br/>An armour divisor in parentheses<br/>modifies that DR first"]

    SUBDR --> LEFT{"Anything left?"}
    LEFT -->|No| FLEX{"Was the armour flexible?<br/>Marked * — cloth, leather, mail.<br/>Scale and plate are not."}
    FLEX -->|No| ZERO["Nothing happens at all."]
    FLEX -->|Yes| BT["BLUNT TRAUMA<br/>1 HP crushing per full 5 points of<br/>basic crushing, cutting or piercing damage<br/>per full 10 for impaling"]

    LEFT -->|Yes| WM["Multiply by the wounding modifier<br/>crushing, piercing, toxic → ×1<br/>cutting, large piercing → ×1.5<br/>IMPALING, huge piercing → ×2<br/>small piercing → ×0.5"]
    WM --> LOC{"Special location?"}
    LOC -->|Vitals| LV["Impaling and piercing become ×3<br/>Knockdown roll at −5"]
    LOC -->|Neck| LN["Cutting becomes ×2<br/>Crushing becomes ×1.5"]
    LOC -->|Skull| LS["×4, and he had DR 2 extra<br/>Knockdown roll at −10"]
    LOC -->|Face| LF["An open helm gives no DR here<br/>Knockdown roll at −5"]
    LOC -->|Groin| LG["Human males: double shock from<br/>crushing, max −8<br/>Knockdown roll at −5"]
    LOC -->|Limb| LL["Impaling and large piercing drop to ×1 here.<br/>Injury caps at the crippling threshold:<br/>HP/2 arm or leg, HP/3 hand or foot"]
    LOC -->|Torso| LT["No change"]

    LV --> INJ["INJURY, rounded down.<br/>Subtract it from his HP."]
    LN --> INJ
    LS --> INJ
    LF --> INJ
    LG --> INJ
    LL --> INJ
    LT --> INJ
    BT --> INJ

    INJ --> SHOCK["SHOCK, next turn only:<br/>−1 per HP lost, maximum −4,<br/>to DX, IQ and skills based on them.<br/>NOT to his defences."]
    SHOCK --> MAJOR{"Was this one wound more<br/>than half his HP?<br/>Or did it cripple a limb?"}
    MAJOR -->|Yes| MW["MAJOR WOUND — HT roll,<br/>at −5 for vitals or face, −10 for skull.<br/>Fail: stunned AND knocked down.<br/>Fail by 5 or more: unconscious."]
    MAJOR -->|No| THRESH{"Where is he on HP now?"}
    MW --> THRESH

    THRESH --> REEL["Below 1/3 HP — REELING<br/>Half Move, half Dodge"]
    THRESH --> COLL["0 HP or less — HT roll at the start<br/>of each turn, at −1 per full multiple<br/>of HP below zero, or he collapses.<br/>A Do Nothing turn needs no roll."]
    THRESH --> DEATH["−1×HP — HT roll or DIE<br/>Fail by 1 or 2: mortally wounded"]
    THRESH --> DEATH2["−2×HP, and every further multiple —<br/>another death check each time"]
    THRESH --> DEAD["−5×HP — dead, no roll"]
    THRESH --> FINE["Still above 1/3 HP —<br/>he is still in the fight"]
```

---

## The cards

### Range — ranged attacks only

| yd | 2 | 3 | 5 | 7 | 10 | 15 | 20 | 30 | 50 | 70 | 100 | 150 | 200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **mod** | 0 | −1 | −2 | −3 | −4 | −5 | −6 | −7 | −8 | −9 | −10 | −11 | −12 |

### Hit location

| Vitals | Neck | Face | Groin | Skull | Eye | Arm / Leg | Hand / Foot | Torso |
|---|---|---|---|---|---|---|---|---|
| **−3** | −5 | −5 | −3 | −7 | −9 | −2 | −4 | 0 |

### Wounding

| cr · pi · tox | cut · pi+ | **imp · pi++** | pi− |
|---|---|---|---|
| ×1 | ×1.5 | **×2** | ×0.5 |

Vitals turns imp and pi into **×3**. Neck turns cut into ×2 and cr into ×1.5. Skull and eye are **×4**.

### Attack modifiers you will use constantly

| | |
|---|---|
| All-Out Attack, Determined | +4 melee, +1 ranged |
| Evaluate | +1 per turn, max +3 |
| Aim | +Acc, then +1 at 2 sec, +2 at 3+ sec |
| Deceptive Attack | −2 per −1 to his defence, floor of 10 |
| Move and Attack | −4 melee and capped at 9; −2 or Bulk ranged |
| Rapid Strike | −6 to each of two attacks |
| Off-hand | −4 |
| Shooting past someone | −4 per intervening figure |
| Light cover / light concealment | −2 each |
| Bad footing — mud, bog, water | −2 or worse, GM's call |
| Cannot see him | −6, or −4 if you know the yard |
| Total darkness | −10, and skill capped at 9 |
| ST below the bow's ST | −1 per point of deficit |

### Defence modifiers

| | |
|---|---|
| Shield DB | +1 / +2 / +3 — adds to Dodge, Parry **and** Block |
| Retreat | +3 Dodge, +1 Parry or Block |
| All-Out Defense, Increased | +2 to one defence |
| Drop prone, against ranged | +3 |
| Stunned | −4 |
| Prone or crawling | −3 |
| Below 1/3 HP | Dodge halved |
| After **your** All-Out Attack | no defence at all |
| Shock | **does not apply to defences** |

---

## The order of the second, in one line

**Pick maneuver → declare options → roll to hit → he rolls to defend → roll damage → subtract DR → apply the wounding modifier → subtract from HP → check shock, major wound, thresholds.**
