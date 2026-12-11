# AICCM — Colossal Cave Adventure

**Active product development:** [AICCM Modern — independent Web application roadmap](PLAN.md). A standalone illustrated interactive-fiction game with selectable 100-point and qualified 430-point configurations, deterministic execution, local ONNX-assisted parsing, persistent state, layered illustrations and progressive SVG exploration maps. No mandatory LLM inference or AGE runtime dependency. Implementation has not begun.

**Preserved research:** [Declarative 430-point edition](editions/declarative-430/README.md) documents the experimental LLM-as-engine source-parity path; its launch gate remains unqualified. The remainder of this README describes preserved AICCM 2.1 chat play and its existing executable reference. Neither historical configuration is superseded as evidence.

AICCM development belongs exclusively to this repository. [age-simwar-runner](https://github.com/robert-kurcina/age-simwar-runner) retains AGE experiments and prior AICCM findings as reference for future AGE development; possible UX/design exchange is deferred and does not imply integration.

A chat-playable, source-derived adventure for ChatGPT, Qwen and other LLMs. The configuration reconstructs the March 31, 1977 Adventure source. AICCM 2.1 adds an explicit five-treasure, 100-point completion objective; this is not the later historical 350- or 430-point edition.

## Play in a chat interface

Download [AICCM-CHAT.md](AICCM-CHAT.md) from this repository (use GitHub's download/raw control). Upload **that one file** to a fresh chat. Do not upload the developer tests or walkthrough, and do not ask the model to summarize the file.

Paste:

```text
Read the complete uploaded AICCM-CHAT.md. Run the game as its GM
using the embedded instructions and all five data sections.
Initialize exactly once; do not reveal hidden map or puzzle information.
Present the opening, then wait for my commands, one action at a time.
Use the documented deterministic RNG if no executable tools are available.
```

No tools or code execution are required for the intended chat protocol. A host that has an executable interpreter may use the reference adapter; a text-only host must follow the same rules and maintain state. Actual reliability depends on the model and its context retention. The upload is not a security boundary. Continue in the same conversation, and stop if the model reports lost state or incomplete source loading.

Commands include compass directions, object actions such as "pick up the lantern", and read-only INVENTORY, SCORE, STATUS, LOOK, HELP and HINT. Bring treasures to the well house: each deposited treasure is worth 20 points, up to 100. Carried items earn no points until deposited. Retrieving a deposited treasure reverses its points. Death or maximum score terminates the run.

## Individual data files (alternative)

- src/engine_schema.json
- src/nodes.json
- src/edges.json
- src/items.json
- src/initial_state.json
- src/llm_execution_guide.md

Use the same GM prompt with these six files instead of the bundle. The bundle is generated from these canonical files; do not edit it manually.

## Source and scope

Source: the supplied adventure.zip, whose March 31 files match [wh0am1-dev/adventure](https://github.com/wh0am1-dev/adventure/tree/master/src) Git blobs 7a18aa05abc17b3cc77118af5ab9923087089846 (data) and b66e219b8a740f60a1cc2b301897d384154f867b (Fortran). Numeric IDs, ordered travel rows, vocabulary, descriptions and object placement derive from that source. See the guide for explicit adaptations and limits. The original source does not define formal scoring or victory; the 100-point score is an AICCM extension. The archive's 350-point walkthrough is not a walkthrough for this edition.

## Developer qualification (contains spoilers)

Node.js 18+, no dependencies:

```sh
node tests/qualify.js
node tools/build-chat-bundle.js --check
```

After changing any canonical game file, run `node tools/build-chat-bundle.js` and commit the regenerated bundle.

The reference adapter is a bounded interpreter, not an exact historical binary port. The tests exercise three complete maximum-score replays, including two without a revealed PLUGH and one using the default tool-free seed, and additional negative cases. The qualification proves an attainable maximum in the modeled configuration, not guaranteed victory for every choice or random sequence and not independent LLM gameplay qualification.
