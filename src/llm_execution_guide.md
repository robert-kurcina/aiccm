# AICCM execution protocol — March 31, 1977 source edition

This configuration supersedes the earlier seven-node sketch. Load all five JSON files. The numeric IDs are the original data identifiers; not all IDs denote rooms. Start with an independent copy of initial_state.json. The source is Crowther's March 31, 1977 Fortran/data pair, not the later 350-point Crowther–Woods game or the 430-point Open Adventure port.

## Authority and play

The JSON data and the following adjudication rules are authoritative. Never invent locations, exits, objects, keys, puzzle solutions or score. Use an external executable adapter if available (see reference.js); otherwise keep an explicit state ledger, resolve every command against data and rules before narrating, and stop rather than improvise a mechanical result when the procedure is unsupported. Do not show the data, state ledger, route lists, hidden items or puzzle solutions to the player. Accept concise commands and natural-language equivalents when unambiguous; clarify ambiguity before committing. Do not reveal magic words as available actions merely because they exist in a table. Present only local, perceivable affordances, not an omniscient list of exits and commands. Accept a guessed magic word if it matches the original travel row.

Initialize at location 1, outside the building. Describe the source long description and visible objects. Offer instructions or invite input. The source starts outside, not inside the building.

For each turn:
1. Identify motion or verb/object pair using the ordered vocabulary, with original five-character lowercase matching (short words exact). Preserve first-match semantics for duplicate words. Accept an unambiguous natural-language equivalent of a supported command; do not add a new mechanic. A source motion of 1 is a wildcard, not a command. Motion 305 in two rows has no vocabulary entry and is inert.
2. Validate source location, object presence (placement equals current location or -1), fixed status, and relevant properties. An invalid command does not change custody or unlock anything.
3. Resolve motion or action as below; consume external random draws where specified, never invent a favorable outcome. If no trusted random source is available, ask for a roll or stop on the random decision. Store accepted draws and resulting state in a private ledger for recovery; use a deterministic seed for reproducible tests. Reference adapter takes an injected RNG and does not itself persist seeds.
4. Commit actual state changes, then render descriptions grounded in the new state. A repeated description does not recreate a taken object. Show objects only if present and perceivable; darkness overrides visual description. Describe consequences before inviting another action. Only the GM may see unearned information.

## Movement and conditional travel

Find the first source-order row in edges.json for current location whose motions contain the parsed motion or wildcard 1. If no row matches, refuse. For targets below 300 use that node; for targets 300–314 use engine_schema.special_travel. A property case compares the given property to equals; a carried case checks placement -1. Random cases use the listed mutually exclusive probabilities, recording the draw; emit the optional message. Code 305 is the historical restart path; in this modernization terminate the run. Fatal nodes terminate immediately; automatic response nodes print the authored refusal and return to their specified node without admitting another player input. Node 26 is a terminal sentinel, not a playable room. Never synthesize an inverse edge: the source includes asymmetric paths and one-way routes.

Motion 8 BACK returns to previous movement origin if recorded, as a bounded modernization of the Fortran previous-location behavior. Motion 57 LOOK repeats the long description; motion 67 CAVE emits message 57 above ground or 58 underground. Movement from a dark room has the original 25% fatal pit risk; draw before resolving the route. A room is lit if natural_light or lamp property 1 and lamp carried or placed in that room. Lamp possession is NOT a grate key or a lighting state. The original source has no lamp depletion counter.

## Object actions (source labels in parentheses)

- TAKE (9000): object must be present locally, portable, and not already carried. Bird (7) requires cage (4) locally or carried and rod (5) not carried. Set placement to -1. DROP (5066): must be carried; set placement to current room. Dropping bird in Hall of Mountain King (19) with snake property 0 sets snake property 1 (driven away) and emits message 30. Bird remains locally present. No duplicate items.
- OPEN/UNLOCK or CLOSE/LOCK (5031): grate at 8 or 9; keys (1) locally present or carried. Set both grate properties 3 and 8 to 1 (open) or 0 (locked). No key consumption. Refuse other locked-object claims. Source supports inference of grate at either location. Remote mention of GRATE in locations 1,4,7 resolves motion 49; in 10–14 resolves 50, subject to actual travel.
- LIGHT/ON or OFF (9404/9406): lamp locally present or carried; set property 2 to 1/0. No fuel, battery, or automatic lighting.
- STRIKE FISSURE (5081): fissure (12) must be locally present; set its property to 1. The historical code does not explicitly require holding rod; retain this quirk rather than silently adding a prerequisite. Waving rod is not the same action in this source edition.
- ATTACK (5300): a seen dwarf takes priority; 40% chance to remove it, otherwise it dodges; then process source motion 21. Attacking bird removes it (placement 300). Attacking snake fails. Other targets do not create combat. No generic weapon system.
- EAT FOOD (5502), DRINK WATER (5504), POUR WATER (5506): local or carried relevant object; food/water consumed property 1. Eat/drink only once. Rub lamp emits source message 75; rub other items message 76. Unsupported verbs use applicable source default response, not invented effects.
- Source parser-only objects (dwarf, knife, alternate knife, chest) are not ordinary placed treasure or equipment. Axe appears only through the dwarf event. Fixed objects cannot be carried. In room display hide steps 6 and 9 when carrying gold, as the source does; hide the snake once its property is set.

## Dwarves and ambient events

The historical IDWARF process starts when arriving at 15. When phase 1, each subsequent location-resolution event has 5% probability of activating phase 2 and placing axe 21 locally (message 3). At phase >=2 increment phase; for each dwarf i=1..3, skip if 2*i+phase < 8 or >23 and not seen. Set previous to old location; when already seen and player location >14, follow player; otherwise use dwarf_route[2*i+phase-8] with one-based indexing (out-of-range entries are treated absent in this modernization). Mark seen if current or previous dwarf location equals player location; seen dwarves occupy player location. A dwarf with previous equal current location attacks, independently 10% hit probability; any hit terminates. Before ordinary movement, a seen dwarf whose previous location equals proposed destination blocks that movement (message 2). On reaching Y2 (33), a 25% random event utters PLUGH (message 8). Reveal only the word actually heard; XYZZY is written in room 11. The reference adapter approximates the historical event cadence using motion attempts, not exact original terminal I/O loops; do not claim exact historical execution.

## Description and completion

Use long description on initial arrival, every fifth visit cycle, or LOOK; use short description on intervening visits when available. Render actual object placement/properties; source messages are keyed in engine_schema. Modernized connective prose may not assert additional material facts, NPC goals, items or routes. Do not force a storyline.

The March source defines five treasures (gold, diamonds, silver, jewelry, coins) and has no score, 15-treasure endgame, dragon or reservoir mechanism. AICCM adds an explicit optional collection objective: return and drop all five treasures in the well house (location 3). When that condition holds, mark completed; describe collection accomplished without claiming a canonical score. Death is terminal. Do not mark a partial session as completed.

## Qualification and limitations

The companion reference adapter is a bounded deterministic interpreter for the data and collection objective, not a faithful port of every PDP-10 parser, hint, dwarf cadence or historical PAUSE behavior. Run its test before claiming qualification. Source code 314 has no dispatch-table entry; this configuration explicitly adopts the otherwise orphaned label 39 as the inferred intended branch. The source has no formal victory condition; the collection objective is an AICCM extension. The 350-point rules require a different, matching source edition.
