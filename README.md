# AICCM — Colossal Cave Adventure

An LLM-playable, source-derived adventure configuration. The current data reconstructs Crowther's March 31, 1977 edition from the supplied Fortran and data pair. It does not implement the later 350-point or 430-point edition.

## Play

Load the following six files into a chat or execution host:

- src/engine_schema.json
- src/nodes.json
- src/edges.json
- src/items.json
- src/initial_state.json
- src/llm_execution_guide.md

Prompt: Read and parse the six files. Initialize the game exactly as specified. Act as the Game Master using only the supported world and mechanics. Present the opening and wait for my actions. Keep the authoritative state private. Do not reveal puzzles or global map information.

The files are available under https://github.com/robert-kurcina/aiccm/tree/main/src after merge. If the host cannot load or execute the configuration, report the blocker rather than substitute invented results.

## Source and scope

Source: the supplied adventure.zip, whose March 31 files match [wh0am1-dev/adventure](https://github.com/wh0am1-dev/adventure/tree/master/src) Git blobs 7a18aa05abc17b3cc77118af5ab9923087089846 (data) and b66e219b8a740f60a1cc2b301897d384154f867b (Fortran). Numeric IDs, ordered travel rows, vocabulary, descriptions and object placement derive from that source. See the guide for explicit adaptations and limits. The five-treasure return objective is a modernization; the source has no formal score or victory. The source archive's 350-point walkthrough is not a walkthrough for this edition.

## Developer qualification

Run `node tests/qualify.js` (Node.js 18+; no dependencies). This is an executable bounded data/route and puzzle qualification, not independent LLM gameplay or exact historical binary equivalence. The reference adapter can also adjudicate a local session; call its exported createGame with the five loaded JSON objects and a trusted RNG.
