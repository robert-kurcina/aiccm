# AICCM 3.0 — Open Adventure 1.22 (430 points)

This independent edition leaves AICCM 2.1 and its 100-point historical configuration untouched. Reference archive: supplied advent-1.22.tar.gz (plain POSIX tar, despite the name), SHA-256 4a6e99ee53041b61509312b2a9fa7d4fc96c4dec19b5f8c993ec75ead26f9d4d. The archive is not vendored; supply your own copy. The generated chat file preserves upstream source notices.

## Chat-only (experimental)

From this directory, Python 3 (no extra dependencies):

    python build_chat.py /path/to/advent-1.22.tar.gz --output AICCM-430-CHAT.md
    python build_chat.py /path/to/advent-1.22.tar.gz --output AICCM-430-CHAT.md --check

Upload only the generated Markdown to a fresh chat and paste:

    Read every source section of AICCM-430-CHAT.md. Run Open Adventure
    in LLM-only mode. Initialize once with seed 1977 and present the
    original opening question. Do not use other editions, external
    walkthroughs, or invent rules. Wait for one input at a time.
    Stop on lost state or uncertainty.

The bundle includes all normative C code, world data, generator, templates and a GM execution protocol, not the walkthrough. Approximately 329 KB; context consumption is substantial. Text-only parity is not established.

## Native-backed (preferred for exact adjudication)

Requires Python 3, PyYAML and POSIX C compiler. Build original engine with deterministic initialization and input-boundary I/O shim. The adapter replays the private command ledger and checks the output prefix before accepting a new input. Use a private session JSON and run serially. Do not change binary or session state midgame. File save/resume is deliberately excluded by the adapter; use a sandboxed original CLI for file I/O parity. No artificial scoring overlay.

    python native.py build /path/to/advent-1.22.tar.gz ./native-build
    python native.py turn ./native-build/advent ./private-session.json --start
    python native.py turn ./native-build/advent ./private-session.json no
    python native.py turn ./native-build/advent ./private-session.json e

The LLM invokes one turn per input and returns the emitted response without inventing anything. For developer qualification, extract the reference archive to a disposable directory and run:

    python native.py check ./native-build/advent /path/to/advent-1.22/tests

## Evidence and scope

Original engine built with system libedit and a compatibility header: win430.log matched win430.chk byte for byte (430 points / 349 game turns). The adapter build matched 87/87 selected seeded independent fixtures; 20 excluded by the test filter (special CLI options, save/resume or no explicit seed). All 353 input-boundary prefixes of the 352-line winning replay were checked, ending in the exact same 430/430 transcript. No independent LLM-only or blind-player qualification has been performed. Re-run tests on any different source or platform; these are recorded results, not claims of universal compatibility.

Next experiment: replay the same command sequence one input at a time against a text-only GM and record first divergence by category; keep the answer key out of the player context. Then conduct blind player tests. Native fidelity and independent LLM performance are separate measures.
