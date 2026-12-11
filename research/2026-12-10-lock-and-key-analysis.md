# AICCM — Lock-and-Key interaction analysis

2026-12-10. Research reference, not gameplay instructions or a new engine specification. **Contains full Adventure spoilers.** Basis: [430-point declarative research bundle](../editions/declarative-430/AICCM-430-RESEARCH.md), Git blob `28df0fc6b4bbc7feb65a964cb559148cfc5e9d82`, inspected on main `9e23d82e12b1d253ba9c4210e3d0cd362b59ff88`. The following records the author's personal-play observations and subsequent source-transcription analysis. Rules G02–G10, A01–A12, command dispatch, scenario travel rows and object records are the evidence. This is not a new differential execution qualification; the 100-point adaptation has not been separately enumerated. Do not expose this research to an ordinary Player or import it into a GM's launch packet.

## Analytical vocabulary

- Lock: a condition restricting a desired outcome.
- Key: an Item, Property, action, relationship, piece of Knowledge or state satisfying that condition.
- Anti-Key: a condition or possession preventing success or producing an adverse outcome.
- Activation: the Action or circumstance applying the Key.
- Outcome: changed state, access, capability, resource or circumstance.

The terminology and categories are analytical abstractions, not original Adventure terminology. A Lock need not be a door; a Key need not be an Item. Conditions can be compound, negative, sequential, stochastic, reversible, consumable or global. Notation: `+` combined conditions, `¬` absence, `→` outcome. Tables summarize material relationships, not complete executable preconditions; source phase, availability, ordering, capacity, RNG and exception rules remain authoritative.

## Physical and traversal Locks

| Lock | Key and activation | Outcome | Reference |
| --- | --- | --- | --- |
| Locked grate | Keys present + Unlock | Cave entrance accessible | A03, G03 |
| Open grate | Keys present + Lock | Cave entrance closed, subject to closure restrictions | A03 |
| Darkness | Local lamp + usable power + Light | Visible surroundings | A04, G04–05 |
| Fissure | Carried black rod + Wave at fissure | Bridge appears | A08 |
| Bridged fissure | Wave rod again | Bridge disappears | A08 |
| Snake | Caged bird + Release | Snake removed, ordinary cave passages open | A02, G03 |
| Rusted door | Oil + Pour | Door passable | A07, G03 |
| Unrusted door | Water + Pour | Door rusted again | A07 |
| High opening above plant | Water plant twice from thirsty state | Climbable to upper passage; further watering cycles state | A07, G03 |
| Narrow Alcove/Plover passage | Carry nothing or emerald alone | Passage accessible | G03 special 1 |
| Troll bridge | Throw treasure at troll | Troll temporarily removed; payment/return state governs passage | A05, G03 special 3 |
| Troll bridge | Release freed tame bear at troll | Troll removed | A02 |
| Ogre | Attack ogre with dwarf present | Ogre removed, dwarves flee | A05 |
| Vending machine obstruction | Attack vending machine | Obstruction toggles | A05, G03 |
| Reservoir | Correct generated magic word at reservoir | Waters part or close | A09, G03 |
| Dangerous cliff ascent | Carry rabbit's foot | Successful ascent instead of fatal fall | G03, LOC_CLIFFACE |

## Knowledge as a Key

| Key | Activation context | Effect |
| --- | --- | --- |
| XYZZY (not ZZYX) | Well house or Debris Room | Magical transit between them |
| PLUGH | Well house or Y2 | Magical transit between them |
| PLOVER | Y2 or Plover Room | Magical transit; carried emerald is dropped before transit |
| FEE → FIE → FOE → FOO | Correct consecutive source utterances | Golden eggs return to original nest |
| Generated magic word (zzword) | Reservoir | Toggle waters |
| Learned maze routes and deposited markers | Maze | Help navigation; no new mechanical capability implied |
| Knowledge of gold restriction | Pit/Hall of Mists | Avoid fatal descent or obstructed ascent |
| Knowledge of rod restriction | Bird Chamber | Enable capture by removing Anti-Key |
| Magazine inscription | Construction site | Clue to extra point for leaving magazine at Witt's End |

References: scenario travel rows, G03, G07, A09–10, hint and object text. Generated word is initialized from seed, and can be learned from the bird under specified conditions. Knowledge is a reward and can subsequently function as a Key. Knowing a word is distinct from physically possessing an object.

## Compound and sequential dependencies

| Combination | Activation | Outcome | Reference |
| --- | --- | --- | --- |
| Bird + carried cage + ¬carried rod + capacity | Capture | Portable caged bird | A01 |
| Caged bird + snake | Release bird, not feed snake | Snake removed | A02 |
| Uncaged bird + carried rod + Misty Pit (STEPS.place) + jade not found | Wave | Jade necklace revealed | A08 |
| Bottle + oil source | Fill | Portable oil | A07 |
| Oil + empty urn | Fill or pour | Oil-filled urn | A07 |
| Oil-filled urn + Light | Ignite | Lit urn | A04 |
| Lit urn + Rub | Rub | Amber and gemstone cavity revealed | A08 |
| Empty cavity + emerald + rug present and eligible state | Insert emerald | Rug can hover | A02 |
| Hovering rug + cliff | Fly | Distant sapphire ledge accessible | A08 |
| Empty cavity + ruby + hovering rug | Insert ruby | Rug returns to floor | A02 |
| Carried trident + uncarried clam | Open clam | Oyster revealed and pearl falls to cul-de-sac | A03 |
| Vase + pillow at drop site | Drop | Vase stays intact (source also permits original pillow location) | A02 |
| Food + untamed bear | Feed | Food consumed; bear sitting, trapped axe released | A06 |
| Keys present + non-untamed bear + locked chain | Unlock chain | Chain freed, live bear contented and carryable | A03 |
| Freed bear + troll | Release bear | Troll removed | A02 |
| Live dragon + Attack + affirmative confirmation | Bare-handed fight | Dragon defeated, rug and blood accessible | A05 |
| Dragon blood + Drink | Consume blood | Blooded state permits understanding bird song | A06, A10 |
| Blooded + bird released in forest + Listen | Hear bird | Generated reservoir magic word revealed; bird departs | A02, A10 |

Lantern is a practical exploration prerequisite for the Bird Chamber, not a direct A01 capture predicate. Source inventory limit and source quirks still apply. Food does not entice the bird into the cage. The Player's personal experiment removing several objects worked because the relevant condition was absence of the black rod, not a general requirement to relinquish all possessions.

### Representative chains (schematic, not walkthroughs)

```text
Carried cage + bird + absence of rod
  → capture → portable bird
  → release at snake → snake removed → new passages
```

```text
Bottle + oil → filled urn → light → rub
  → amber + cavity
  + emerald + eligible rug → hovering rug
  → fly at cliff → sapphire ledge
```

```text
Dragon + attack + consent → blood → drink → blooded
  + captured bird → release in forest → listen
  → learned generated word → reservoir crossing
```

These are dependency chains rather than compulsory quest sequences. Several prerequisites can be acquired in different orders. They are not assertions that every prerequisite is already locally available, or that a single linear walkthrough captures every source branch.

## Anti-Keys and adverse combinations

| Combination | Outcome | Reference |
| --- | --- | --- |
| Nugget carried + descend Misty Pit | Fatal fall | G03, LOC_PITTOP |
| Nugget carried + ascend from Hall of Mists | Ascent obstructed | G03, LOC_MISTHALL |
| Rod carried + capture bird | Bird evades | A01 |
| Feed bird | No capture | A06 |
| Feed snake with bird present | Bird devoured in ordinary cave | A06 |
| Release bird at live dragon | Bird destroyed | A02 |
| Attack bird in ordinary cave | Bird killed | A05 |
| Feed dwarf with food present | Increased dflag, food not consumed | A06 |
| Throw axe at untamed bear when dwarf absent | Axe inaccessible | A05 |
| Carry bear across troll bridge using special crossing | Bridge wrecked; bear and Player die | G03 special 3 |
| Drop vase without protection outside original pillow location | Vase damaged | A02 |
| Fill carried vase at liquid source | Vase shattered | A07 |
| Oil + plant | No useful growth | A07 |
| Water + empty urn | Water wasted; urn not fueled | A07 |
| Water + unrusted door | Door rusts | A07 |
| Excess inventory + narrow passage | Passage blocked | G03 special 1 |
| Carried clam/oyster + southern shell-room exit | Exit blocked | G03 |
| Continued movement in darkness, under configured conditions | Probabilistic fatal pit fall | G02 |
| Close waters from reservoir bottom | Death | A09 |
| Cliff ascent + ¬rabbit's foot | Fatal fall | G03 |
| Pirate encounter + eligible carried treasure | Treasure stolen | G09 |
| Exhausted lamp + no natural light | Loss of reliable visibility, increased hazard | G02, G04–05 |

The author's proposed `(Dwarf + Nugget) → Dead` is **not** an explicit configured interaction. Nugget impedes traversal independently of dwarf attacks; their hazards may compound during play. Do not invent a direct nugget/dwarf death rule.

## Probabilistic Keys: dwarf hostility

For an eligible ordinary dwarf attack, G08 draws a value in 0..999 and hits when it is less than `95*(dflag-2)`. For a qualifying thrown axe at a dwarf, A05 draws 0..6 and misses when the draw is less than `dflag`. Thus, for the ordinary active range:

```text
P(knife hit | eligible draw) = clamp(95*(dflag-2)/1000, 0, 1)
P(axe success | eligible draw) = clamp((7-dflag)/7, 0, 1)
```

| Feed interactions with food present | dflag starting from 3 | Dwarf hit | Axe success |
| ---: | ---: | ---: | ---: |
| 0 | 3 | 9.5% | 57.14% |
| 1 | 5 | 28.5% | 28.57% |
| 2 | 7 | 47.5% | 0% |
| 3 | 9 | 66.5% | 0% |
| 4 | 11 | 85.5% | 0% |
| 5 | 13 | 100% (clamped) | 0% |

These are nominal conditional probabilities over the configured draw range, not measured encounter outcomes or a full analysis of the deterministic LCG distribution. Activation, actor movement, eligibility, draw order, source phase and other hazards still matter. dflag starts at other values during initialization/activation. The original personal run lacks a complete authoritative trace, so actual odds and deaths cannot be reconstructed from its reported prose.

Food is a beneficial Key for bear, ineffective for bird and detrimental for dwarf. The target and state determine its effect, not a universal food capability.

## Resource Keys

| Resource | Lock or opportunity | Effect |
| --- | --- | --- |
| Coins | Vending machine | Obtain batteries, consume coins |
| Fresh batteries | Low lamp life | Add 2,500 units under automatic replacement conditions (limit <=30; lamp and batteries present) |
| Inventory capacity | Acquisition | Ordinary carry limit seven; preserve ordered/co-carry source semantics |
| Treasure | Troll | Temporary paid passage |
| Golden eggs + magic sequence | Spent/relocated eggs | Return eggs to nest, subject to source conditions |
| Remaining reincarnations + acceptance | Death before closure | Continue, with possession relocation and score cost; third death terminates |
| Score points | Accepted hints | Information at cost; lamp allowance can change |
| Time and lamp power | Exploration | Limited viable light and progression cadence |

References: G05–07, G10, A01–02, A05, A09. Host automatic durability is not paid source suspension.

## Global and terminal progression Locks

| Lock | Key | Outcome |
| --- | --- | --- |
| Pirate chest absent | Eligible pirate encounter/treasure theft or configured late-game condition | Chest and message appear |
| Cave closure | All treasures discovered (tally zero) + qualifying deep turns outside Y2 | Closing countdown reaches trigger |
| Endgame repository | Closing countdown expires | Player relocated; inventory/state transformed |
| Treasure points | Discovery and deposition in required condition | Score awarded per treasure and source class |
| Magazine bonus | Magazine left at Witt's End | One point |
| Highest endgame bonus | Closed cave + found explosive rod + appropriate placement + Blast from correct location away from rod | Victory bonus 45 |
| Inferior endgame outcome | Blast with explosive rod HERE, or from northeast with rod not HERE | Splatter bonus 25 or defeat bonus 30 |
| Sleeping dwarves | Wake or certain disruptive actions | Terminal consequences |
| Maximum 430 | All required score conditions, highest endgame outcome and avoidance of deductions | Maximum score possible |

References: G05, G07, G09, A08, A11. Treasure discovery does not automatically win the full Adventure. The Short adaptation has different victory rules.

## Taxonomy

| Category | Example |
| --- | --- |
| Physical | Keys unlock grate |
| Informational | XYZZY enables transit |
| Spatial | Correct activation location |
| Possessional | Carry rabbit's foot |
| Absential (negative predicate) | Do not carry rod |
| Behavioral | Release bird rather than feed snake |
| Relational | Food effects vary by target |
| Compound | Cage + bird + absence of rod |
| Sequential | Oil → urn → light → rub |
| Quantitative | Inventory limit |
| Consumable | Coins spent on batteries |
| Renewable | Eggs returned by magic |
| Reversible | Toggle fissure bridge |
| Transformative | Untamed bear becomes tame |
| Probabilistic | Axe against dwarf |
| Temporal | Lamp depletion and closure |
| Detrimental | Feeding dwarf increases hostility |
| Global | All treasures discovered enables closing |
| Terminal | Correct endgame detonation |

These categories overlap; a single relationship can belong to several. No need to introduce separate runtime classes for each.

## General interaction abstraction

```text
Actor + Action + Target + Conditions → Effects
```

Examples:

```text
Actor: Pivoton
Action: FEED
Target: Bear
Conditions: Food present, bear untamed
Effects: Food consumed, bear sitting, trapped axe released

Actor: Pivoton
Action: FEED
Target: Dwarf
Conditions: Food present
Effects: dflag +2, food not consumed

Actor: Pivoton
Action: CAPTURE (source CARRY)
Target: Bird
Conditions: eligible bird present, cage carried, rod not carried, capacity
Effects: Bird caged and portable
```

This abstraction is useful for analysis and parser/engine interface design, but does not replace the actual ordered source semantics. A parser can recognize a request beyond the game configuration without the engine silently executing a different action. Authored finite interactions are both a source of puzzle coherence and a limit on open-ended experiential agency.

## Research implications and boundaries

For AICCM Modern: preserve these authored dependencies, clues and state transitions while improving latency, parser coverage, fixed visual ontology, layered illustrations, Knowledge-based maps and UX. Do not expand mechanics or add an inferred relationship solely because it is plausible. New systemic interactions belong to a separately authorized Extended profile.

For future AGE research, the possible analogy is Item → Utility; state → Property; physical Key → Item/capability; informational Key → Knowledge; compound Key → combination of Properties; Action restrictions → preconditions; probabilistic Key → Test; hostility → Denizen disposition; consumption → resource expenditure; changed access → new Adventure affordance; dependency chain → Adventure progression. The hypothesis is that a creative GM could conceive interesting context-sensitive relationships among existing Properties and a deterministic runtime could preserve their approved consequences. AICCM's authored combinations do not establish that dynamically generated combinations work, nor do they prove AAA experiential quality.

The creative challenge is not merely inventing new Keys and Locks: an existing thing can be a Key in one context, a Lock in another and a liability in a third. Preserve this as reference, not an instruction to implement a generalized lock-and-key subsystem or couple AICCM to AGE. AICCM product development remains independent; any later transfer of ideas to AGE requires separate review.

## Qualification limits

This document captures the preceding discussion and source-derived analysis, including explicit distinctions between direct mechanics, practical prerequisites and hypotheses. It adds precision to the original summary where needed (XYZZY spelling, lamp not a direct capture predicate, no direct dwarf+nugget rule, capacity and eligibility caveats, source-specific endgame bonuses). It is not an exhaustive enumeration of every possible ordered branch, does not certify executable 430 parity, and does not claim independent replay of the personal session. No canonical game configuration, source fixture, runtime or AGE repository is changed by this research record.
