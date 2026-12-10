# Declarative 430-point edition — source-parity admission plan

2026-12-10. This replaces the direction of PR #3, not the preserved 2.1 historical experiment. The C executable and its YAML/generator/test fixtures are developer ground truth only. Runtime must be JSON-only for an LLM, analogous to AIMythos. Do not load source code, regression commands, or answer keys during play.

## Intended game, minus terminal UX

Preserve all substantive 1.22 gameplay: ordered travel, special travel, object states and custody, limits, interactions, actors, randomness, event cadence, discovery, scoring, penalties, death/reincarnation, closure and endgame. Natural-language mapping and a free-form creative GM replace terminal command editing, terse outputs and display conventions; not player consent or game mechanics. A source command (including SCORE, INVENTORY, LOOK and failed recognized inputs where the source counts them) retains its source turn cost. Extra chat clarification without submitting a source command is separate. Native saves charge 5 points; ordinary transparent host durability/checkpointing is not a player-requested suspend and must not enable free rerolls or rollback. Pin source mode (normal, not oldstyle), initialization and RNG. Treat developer seed/waste as fixture controls, not ordinary player affordances.

## Ordered gates

1. Extract ordered vocabulary, complete world records and initial state from the archive. Include state labels, location flags, hint references, dual-placement/fixed status, object presentation order and symbolic IDs. Preserve source data rather than inventing paths. The extractor in this directory is a first tranche, not a playable complete game.
2. Translate source control flow into declarative game and action rules. Every executable semantic branch must be represented by ordered conditions and effects or an explicit UX-only omission. Include the special travel fallback rule (after initial motion match, a failed condition skips equivalent adjacent rows; the next distinct entry is tried even if its verb differs), dwarf/pirate cadence, dynamic room and object changes, exact LCG consumption, score modes, timers and pending yes/no questions. Preserve source quirks unless a declared adaptation is independently tested.
3. Produce five JSON sections (game outlay, state system, action system, scenario outlay, initial state) and a generated chat Markdown containing only those sections. Add a rule coverage ledger with source function, rule ID, boundary cases, fixture and grade. Block launch if a semantic rule is missing or source data digest mismatches. Keep source and native reference out of GM launch context.
4. Run differential source-command replay with state/outcome comparison per boundary, not just final score. Start with focused fixtures for movement, inventory, hints, death and random hazards; require all supported mechanics and full win430 (430/430 in 349 turns with fixture seed/commands). Record first divergence and distinguish state, resolution, rendering and parser errors. Native-only transcript pass is not LLM-only parity. Test both short independent runs and fresh-context recovery. No claim of complete qualification until evidence.
5. Compare literal vs creative presentation of identical authoritative observations. Then test free-form gameplay, full vs scoped GM knowledge, and 24 meaningful decisions with a Vanilla GM, without DXD, AGE GM guidance, Fear! or Sarna Len. Preserve player agency, source puzzles and material outcomes. No compelled menu, prose length, drama or solution. Allow compatible nonmaterial detail; retain source clues. Closed-world fidelity is not proof of general narrative creativity.

## State and access

Use logical revisioned JSON snapshots, append-only receipts and a private pending interaction field first. Store/retrieve via trusted host if available; no SQL exposed in default GM packet. A host may validate shape, revision, references, invariants, and atomic commit; it may not secretly adjudicate with C. Pure-chat state is a weaker, unenforced treatment. Consider SQLite only if transactional durability, indexed retrieval or fresh-context recovery has a demonstrated need. Keep identical semantic payload when testing storage. No raw database/schema or unused RNG/candidate future outcomes in creative prompts; supply all relevant world facts, threats, opportunities, earned discoveries and committed consequences. Full GM-authorized semantic exposure is a comparison arm, not an instruction to reveal secrets to the player. Genuine role separation requires separate model contexts and host-enforced permissions; prompt-only masking is not security.

## Current status

World/initial-state extraction and core rules first tranche; action and control-flow translation still requires review, differential testing and completion. No playable parity bundle admitted. No C/Python code is required in the eventual gameplay configuration; extraction/validation tools are developer-only.

## First-tranche verification

The supplied archive digest is 4a6e99ee53041b61509312b2a9fa7d4fc96c4dec19b5f8c993ec75ead26f9d4d. Run (developer only, Python 3 with PyYAML):

    python extract_configuration.py /path/to/advent-1.22.tar.gz ./generated

A local extraction using the committed extractor text succeeded: parsed JSON round-tripped to the exact parsed YAML structure, including ordered arrays; 185 location records, 623 travel rows, 70 object records including sentinel (69 initialized objects), 20 treasures, 6 actors, 62 placed primary/fixed object copies. Every initial placed copy's room membership was checked against initialized positions, with no duplicate or omitted copies. These checks are not a differential comparison against the C struct, object description order, gameplay branches or model behavior. The three checked-in draft rule JSON files and two generated JSON files are the proposed configuration, not a launch bundle. No chat-bundle generator or play admission until remaining semantic coverage and qualification gates pass.

## Source phase and state-oracle increment

- Game outlay now includes P01–P09, the source command state machine and pending answer contract; action system includes ordered vocabulary, object availability exceptions, verb routing and exact carry/drop/light/extinguish branch transcriptions. No source code runs in the intended LLM gameplay treatment.
- Developer-only state oracle:

      python extract_configuration.py /path/to/advent-1.22.tar.gz ./generated
      python state_oracle.py /path/to/advent-1.22.tar.gz ./generated ./oracle-evidence

  Use a new output directory. Requires Python 3, PyYAML and POSIX C compiler. The oracle compiles a disposable copy with deterministic seed and I/O/trace instrumentation, captures source logical state at input/confirmation boundaries and termination, compares initial state and the full supplied winning transcript. Never upload oracle output or fixture commands to a gameplay GM/player. Internal continuation locals and individual random draw records are not yet captured; boundary RNG state is captured.
- [Qualification record](qualification-first-increment.json): no initial-state differences on compared scalars, ordered object lists, object states, dwarves, hints and RNG; 353 native boundary records, 349 final turns, 430 points, identical supplied transcript. The additional manual forecast probe matches 15/15 boundaries on seven selected state fields. This is not a full declarative replay, nor independent LLM qualification.
- Next: finish exact source branch/message/phase transcriptions for A03 and A05–A12; review special travel and actor/hint algorithms against traces; capture pending continuation and draw-order evidence; then differential LLM gameplay. Keep the launch gate closed.

## Ordered action and extended oracle increment

All 12 action families now have explicit source-ordered branch transcriptions, including exact message identifiers, confirmation paths, fallthrough/delegation and phase returns. This is transcription coverage, not demonstrated execution parity. The declarative launch gate remains closed.

Developer-only: `python oracle_draws.py /path/to/advent-1.22.tar.gz ./extended-evidence` records seeds, draw ranges/results, command cursors, and tagged confirmation entry points in addition to the prior boundary oracle. Eleven selected fixture replays preserve the base oracle's transcripts and boundary states; 3,756 draws and 1,913 boundary RNG states check against the declared LCG. Native fixture commands and output remain private test data, not runtime configuration. Snapshot save/resume filename prompts and complete continuation locals are not captured. The probe records 15/15 predicted liquid/custody boundaries (90 selected property values). See `qualification-ordered-actions.json`.

Next: reconcile helper and travel semantics, autonomous actors, hints and closure against source and traces; add source-to-rule coverage ledger and declarative bundle/admission check. Then conduct independent LLM-only replay without an answer key. Do not confuse the oracle with the game engine or migrate storage.

## Core semantics and experimental bundle increment

Normalized movement tables now come from the pinned source generator at development time. They retain 878 compiled travel entries (including sentinel), 185 tkey indices, 185 condition masks (including initialization-derived FORCED), and object-state symbols. Local comparison against compiled C data matched all travel entries, tkey indices and masks. This is exact data extraction, not execution parity. Reproduce with:

    python verify_tables.py /path/to/advent-1.22.tar.gz

The game outlay now reconciles G02/G03/G05/G06/G08/G09/G10 against source control flow: BACK fallback, failed conditional travel, special destinations, scratch newloc during actor scan, dwarf death continuation, hint loop continuation, timers and endgame stash order. The state system distinguishes ordered object lists from placements and documents message interpolation and source quirks. See coverage-ledger.json for 14 source-function groups and candidate fixtures. All 10 game rule IDs, 9 command-phase IDs and 12 action family IDs are present and parsed, with ordered rules for each action family. This is structural coverage, not branch qualification.

Developer-only generation of a JSON-only experimental bundle:

    python build_research_bundle.py /path/to/advent-1.22.tar.gz AICCM-430-RESEARCH.md --experimental
    python build_research_bundle.py /path/to/advent-1.22.tar.gz AICCM-430-RESEARCH.md --experimental --check

The builder generates scenario and initial state from the pinned archive, inserts normalized tables, and emits five JSON sections. It rejects ordinary release invocation, missing rule IDs, incomplete action-family structure, wrong edition and source digest. It excludes C, source generator code, test commands, oracle output and walkthrough. This experimental-only permission supersedes the earlier blanket draft launch restriction for explicitly authorized research; ordinary parity release remains blocked. Extraction and the repository JSON structural checks were exercised separately; the combined CLI has not been run against a checked-out branch in this increment. Verify the generated artifact before experimental use.

For the first independent test, choose literal rendering, feed source commands one boundary at a time, request a private audit receipt from the adjudicator and compare it outside the model with the C state oracle. Do not give the model expected results or a future command sequence. Preserve the first divergence and distinguish command mapping, state, rule selection, random draws and prose. Test fresh context at an immutable pending/command boundary. Only then compare Vanilla GM realization of matched semantic observations; do not adopt additional AGE guidance, SQLite or a new runtime in this increment.

Remaining limits: source-function mapping does not establish exhaustive branch correctness; no independent LLM differential replay, save/resume adaptation qualification, complete continuation-local capture, or creative-play result. No claim of a fully playable parity release.

## First state-informed Pivoton pilot — 2026-12-10

Author requested a ChatGPT Pivoton experience before personal human play. A preliminary fixed-command state forecast (29 inputs, 26 source turns, three confirmation answers) matched all 570 selected values at 30 native boundaries and the expected terminal score. Then an exploratory free-form 24-decision Pivoton/Vanilla GM session, with three explicitly grouped multi-command intents, reached an unresolved command boundary after 27 source turns. The adjudicator forecast and creative transcript were frozen before the corresponding C replay. All 435 selected values across 29 intended boundaries, 10 final object records, six final actor records and seven post-initialization RNG draws matched the native oracle. The C harness adds a quitgame terminal when input ends at EOF; retain that row separately, not as a Pivoton decision or story ending. No full-state or independent model qualification.

The full creative transcript and compact qualification rows are retained in [research/first-pivoton](research/first-pivoton/) — **spoilers; do not open before personal play**. The creative transcript's exact Git blob is d0a441604540043017fa456910ca15bf6e5a1fdc. The forecast archive additionally retains the original pre-oracle JSON, observed rows, native literal transcript and SHA-256 digests. The player/GM/adjudicator were logical roles in one context with prior source knowledge. RNG arithmetic received tool assistance; the C engine was invoked only after predictions and prose were written. The trial does not demonstrate blind puzzle discovery, isolated cognitive offloading, causal creative improvement, or human enjoyment. A short original-game path contains substantial navigation and supplies; do not conflate descriptive elaboration or correct state with AAA play.

Next: verify the exact assembled research bundle from the merged repository and pinned archive; do not use the prior C-source chat bundle. Direct repository-to-local download was unavailable in this chat runtime, so the probe used the exact rules retrieved through the connector and previously generated scenario/initial data; the complete assembled CLI remains unverified. Use a fresh adjudicator context without source/fixture/forecast exposure, and independent player/creative context with only authorized observations where supported. Preserve first material divergence and compare actual per-boundary receipts against the oracle afterwards. Author personal run follows the assistant pilot with a fresh opening, no spoilers or inherited state. Clearly identify exploratory status and avoid forcing a 430-point walkthrough as a prerequisite for a human experience. Defer new state storage and additional AGE directives. No new source transcription or native-only bulk replay absent a reproduced material blocker.
