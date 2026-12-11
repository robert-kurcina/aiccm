Yes. I think AICCM provides the basis for something considerably more useful than a procedural puzzle generator: a **setting-independent generator of stateful interactions, dependencies, consequences and emergent Adventure opportunities.**

I examined the existing [AICCM Lock-and-Key interaction analysis](https://github.com/robert-kurcina/aiccm/blob/main/research/2026-12-10-lock-and-key-analysis.md?utm_source=chatgpt.com), which documents the interactions derived from the 430-point Colossal Cave Adventure configuration.

The most significant finding is that a Key is not inherently beneficial, nor is a Lock necessarily an obstruction. Their roles are contextual.

Consider Food in AICCM:

| Target                   | Action | Outcome                                   |
| ------------------------ | ------ | ----------------------------------------- |
| Bear                     | Feed   | Bear becomes tame; axe becomes accessible |
| Bird                     | Feed   | No useful effect                          |
| Dwarf                    | Feed   | Dwarf hostility increases                 |
| Snake, with bird present | Feed   | Bird is destroyed                         |

The same Item can be a Key, an Anti-Key, or irrelevant depending upon the Target, Action and surrounding Properties.

That distinction is fundamental to generating complicated, interconnected scenarios rather than merely generating sequences of fetch quests.

# **1. Generalized interaction model**

I would provisionally call this a **Procedural Interaction Grammar (PIG)**. The name is secondary to its function.

The fundamental unit would be:

```
Actor + Action + Target + Context
    + Preconditions
    + Resolution
    → Effects
```

Where:

| Element    | Purpose                                                               |
| ---------- | --------------------------------------------------------------------- |
| Actor      | The Pivoton, Denizen, faction or other agent                          |
| Action     | What the Actor attempts                                               |
| Target     | What the Action affects                                               |
| Context    | Location, time, circumstances and relationships                       |
| Lock       | Condition restricting an outcome                                      |
| Key        | Property or combination satisfying a condition                        |
| Anti-Key   | Property or combination inhibiting success or worsening an outcome    |
| Resolution | Deterministic, probabilistic or conditional adjudication              |
| Effect     | A change to the authoritative game state                              |
| Affordance | A newly available opportunity for Action                              |
| Clue       | Observable information allowing the Player to discover an interaction |
| Cost       | Something expended, sacrificed or placed at risk                      |

The generator would create relationships between these elements rather than generate predefined narrative sequences.

A precision worth preserving from AICCM: feeding the snake when the bird is present is a destructive interaction involving the bird, not necessarily the Food Item. The exact activation conditions matter.

# **2. Generalized pattern library**

Rather than implement dozens of specialized puzzle classes, I would establish a relatively small library of patterns which the generator can parameterize and combine.

## **Elementary patterns**

| ID  | Pattern            | Abstract relationship                | AICCM example                                   |
| --- | ------------------ | ------------------------------------ | ----------------------------------------------- |
| P01 | Direct Key         | A enables B                          | Keys unlock grate                               |
| P02 | Anti-Key           | A inhibits B                         | Rod prevents bird capture                       |
| P03 | Compound Key       | A AND B enable C                     | Bird and cage                                   |
| P04 | Alternative Key    | A OR B enables C                     | Treasure or tame bear defeats troll obstruction |
| P05 | Exclusive Key      | A must be present without B          | Cage without rod                                |
| P06 | Threshold          | Quantity of A determines B           | Inventory capacity                              |
| P07 | Contextual Key     | A enables B under circumstance C     | XYZZY at specific locations                     |
| P08 | Knowledge Key      | Discovery of A enables B             | Reservoir magic word                            |
| P09 | Capability Key     | Capability A enables Action B        | Understanding bird song                         |
| P10 | Behavioral Key     | Performing A rather than B enables C | Release rather than feed                        |
| P11 | Relational Key     | Relationship with A enables B        | Taming the bear                                 |
| P12 | Spatial Key        | Position A enables B                 | Correct position for endgame Blast              |
| P13 | Temporal Key       | Time or timing enables B             | Cave closure countdown                          |
| P14 | Probabilistic Key  | A modifies likelihood of B           | Dwarf hostility affects attack odds             |
| P15 | Conditional Hazard | A causes an adverse outcome under B  | Gold nugget during descent                      |

## **Transformative patterns**

These are particularly important because they allow the world to evolve.

| ID  | Pattern        | Abstract relationship               | AICCM example                       |
| --- | -------------- | ----------------------------------- | ----------------------------------- |
| P16 | Transformation | A becomes A′                        | Untamed bear becomes tame           |
| P17 | Combination    | A + B produces C                    | Oil and urn                         |
| P18 | Consumption    | A is expended to obtain B           | Coins purchase batteries            |
| P19 | Restoration    | A restores depleted B               | Replacement batteries               |
| P20 | Reversal       | A reverses an earlier effect        | Water rusts the door again          |
| P21 | Toggle         | A alternates between states         | Fissure bridge                      |
| P22 | Accumulation   | Repeated A changes B                | Watering the plant                  |
| P23 | Degradation    | A becomes progressively less useful | Lamp power depletion                |
| P24 | Substitution   | A performs the function of B        | Bear substitutes for troll payment  |
| P25 | Destruction    | Applying A permanently removes B    | Releasing bird at dragon            |
| P26 | Generation     | A creates a new Item or opportunity | Rubbing urn reveals amber           |
| P27 | Conversion     | A changes into a different resource | Hint purchases Knowledge with score |
| P28 | Escalation     | A increases the severity of B       | Feeding dwarf increases hostility   |

## **Compositional patterns**

These operate upon multiple elementary or transformative interactions.

| ID  | Pattern               | Description                                                      |
| --- | --------------------- | ---------------------------------------------------------------- |
| C01 | Chain                 | One interaction produces the Key for another                     |
| C02 | Convergence           | Several independent dependencies satisfy a Lock                  |
| C03 | Divergence            | One Key enables several opportunities                            |
| C04 | Branch                | Different solutions produce different consequences               |
| C05 | Competition           | Multiple Locks compete for the same finite Key                   |
| C06 | Mutual exclusion      | Resolving one opportunity eliminates another                     |
| C07 | Feedback              | An outcome modifies an earlier interaction                       |
| C08 | Cascading failure     | One adverse outcome enables further hazards                      |
| C09 | Cascading success     | One achievement creates additional opportunities                 |
| C10 | Delayed consequence   | An Action changes circumstances later                            |
| C11 | Emergent interference | Independently established interactions affect one another        |
| C12 | Global convergence    | Several objectives collectively trigger a world-state transition |
| C13 | Terminal resolution   | A combination determines the Adventure's ending                  |

These 41 patterns constitute an initial analytical vocabulary, not 41 independent runtime mechanisms. Many reduce to the same predicates, state changes and resolution functions.

# **3. Combining patterns**

The generator becomes much more interesting when it combines patterns rather than selecting them individually.

### **A. Sequential dependency**

Acquisition → Transformation → Acquisition → Access. The simplest dependency chain.

### **B. Compound dependency with Anti-Key**

AICCM bird capture belongs to this family: cage carried, bird available, rod absent.

### **C. Alternative solutions with differing consequences**

All three solutions may permit access, but each changes the world differently.

### **D. Interdependent opportunities**

Shared Keys, conflicting opportunities, and consequences that alter subsequent availability.

Pattern D is especially desirable for AGE Narrative. It creates dilemmas rather than merely obstacles. The Player is not simply determining how to progress; the Player is deciding what kind of progress is desirable.

# **4. The underlying computational model**

I would represent an Adventure as a **guarded state-transition system**, with a dependency hypergraph derived from it for analysis.

An ordinary graph is insufficient on its own because an interaction might simultaneously require an Item, Knowledge, a particular NPC disposition, absence of another Item and a specific location.

The executable representation would use a small set of composable operators.

| Operator         | Purpose                                        |
| ---------------- | ---------------------------------------------- |
| `ALL`            | All predicates must be satisfied               |
| `ANY`            | At least one predicate must be satisfied       |
| `NOT`            | Predicate must not be satisfied                |
| `COMPARE`        | Numeric or ordinal comparison                  |
| `TEST`           | Invoke the appropriate rules-system resolution |
| `SET`            | Change a Property                              |
| `ADD` / `REMOVE` | Modify an association or resource              |
| `INCREMENT`      | Modify a quantity or clock                     |
| `CREATE`         | Instantiate an authorized entity               |
| `MOVE`           | Change a location                              |
| `SCHEDULE`       | Establish a delayed event                      |
| `REVEAL`         | Change an Actor's Knowledge                    |
| `TERMINATE`      | End an Adventure or Actor's participation      |

A Key or Anti-Key does not necessarily require its own entity type. Its role can be derived from how a Property participates in an interaction.

This keeps the implementation small while permitting considerable combinatorial complexity.

For example, an illustrative declarative representation of the AICCM bird interaction might be:

```
{
  "id": "capture_bird",
  "patterns": ["P02", "P03", "P16"],
  "action": "CAPTURE",
  "target": "bird",
  "requires": {
    "all": [
      { "present": "bird" },
      { "carries": "cage" },
      { "not": { "carries": "black_rod" } },
      { "capacity_for": "bird" }
    ]
  },
  "resolution": "deterministic",
  "effects": [
    { "set": ["bird.state", "caged"] },
    { "attach": ["bird", "cage"] }
  ],
  "on_blocked": {
    "black_rod": "bird_evades"
  }
}
```

This is a schematic representation, not a replacement for the complete AICCM source semantics.

The same structure could support a deterministic interaction in an AICCM-equivalent Adventure or a DXD Test involving an Attribute, Skill, Trait and other relevant modifiers in AGE Narrative.

The interaction system should delegate such Tests to the existing rules authority rather than reimplement DXD.

# **5. A generated Adventure**

Consider a generator configured with the following parameters:

### **Adventure generator — proposed configuration**

Illustrative configuration interface, not a connected generator.Setting

Sarna Len

Fear!

SH44SER

Solo City

Significant Locks

#### **9**

Maximum dependency depth

#### **4**

Target proportion of Locks with Anti-Keys

#### **15%**

Desired solutions per major Lock

#### **3**

Hazard severity

LowMediumHigh

Permit irreversible consequences

Anti-Key-bearing Locks (target)

# **1**

Dependency depth limit

# **4**

Generate example scenario

Additional parameters could control Knowledge dependencies, NPC involvement, resource scarcity, time pressure, reversibility, spatial distribution, combat, competing objectives and dramatic significance.

These parameters describe the desired complexity, not a guarantee of generated quality.

## **Example: Sarna Len — The Drowned Sanctum**

The Pivoton needs to recover a relic from a partially submerged sanctum beneath an occupied settlement.

Schematic Adventure dependencies. Route alternatives converge before the final objective, while ritual Knowledge is an independent dependency.

| Lock or opportunity  | Key                                       | Anti-Key or complication          |
| -------------------- | ----------------------------------------- | --------------------------------- |
| Smuggler cooperation | Favor, payment or persuasion              | Association with magistrate       |
| Official access      | Authority writ                            | Outstanding criminal accusation   |
| Hidden entrance      | Smuggler's Knowledge                      | Patrol alertness                  |
| Ancient inscription  | Appropriate Knowledge or Skill            | Damaged inscription               |
| Flooded chamber      | Drainage mechanism or swimming capability | Heavy equipment                   |
| Mechanical drain     | Tools and Engineer Test                   | Damaged mechanism                 |
| Magical ward         | Ritual Knowledge                          | Incompatible magical effect       |
| Relic extraction     | Neutralized ward and physical access      | Rising water                      |
| Escape               | Available return route                    | Flooded or guarded exit           |
| Relic ownership      | Successful extraction                     | Competing claimant                |
| Faction alliance     | Return relic                              | Delivering relic to rival         |
| Safe settlement      | Maintain political stability              | Exposure of the sanctum's secrets |

Now consider the implications:

- The magistrate's writ provides legitimate access but may alienate the smuggler.
- The smuggler provides a safer physical route but potentially creates political liabilities.
- Heavy equipment helps during Technical Combat but creates difficulties during submerged traversal.
- Draining the chamber provides access but might expose the sanctum to competing factions.
- Recovering the relic creates a new Lock: deciding who should possess it.

The Adventure changes character as it progresses. It begins as infiltration or investigation, becomes hazardous exploration, and concludes with a potentially violent or political confrontation.

That is more desirable than merely generating twelve doors with twelve corresponding Keys.

# **6. Setting independence**

The same pattern structures can be instantiated using different setting ontologies.

| Abstract pattern   | Sarna Len           | Fear!                     | SH44SER                      | Solo City             |
| ------------------ | ------------------- | ------------------------- | ---------------------------- | --------------------- |
| Access Key         | Guild seal          | Security credential       | Diplomatic authorization     | Gate permit           |
| Anti-Key           | Cursed relic        | Contamination             | Revoked clearance            | Wanted status         |
| Transformative Key | Tamed beast         | Reprogrammed device       | Reconfigured equipment       | Recruited ally        |
| Knowledge Key      | Ancient incantation | Experimental procedure    | Intelligence dossier         | Local rumor           |
| Relational Key     | Patron's Favor      | Survivor's trust          | Denizen allegiance           | Merchant relationship |
| Temporal Lock      | Ritual window       | Containment failure       | Evacuation deadline          | Night closure         |
| Escalation         | Faction hostility   | Entity activity           | Military alertness           | Watch patrols         |
| Compound Key       | Relic and ritual    | Equipment and access code | Authorization and capability | Evidence and witness  |
| Conditional hazard | Magical corruption  | Exposure                  | Environmental damage         | Hostile district      |
| Global convergence | Ritual completed    | Facility containment      | Mission readiness            | Political resolution  |

These are proposed scenario ingredients, not assertions of existing setting canon.

The setting-specific data would determine which combinations are legitimate, which Properties are available, and what resolution rules apply.

A particularly useful design principle is **functional equivalence without fictional equivalence**. A guild seal, security credential and diplomatic authorization may all satisfy the same abstract access pattern, but their acquisition, use and consequences differ significantly.

# **7. Generating an Adventure programmatically**

I would not begin by randomly generating hundreds of interactions and hoping that they combine into a playable Adventure.

Instead, generate a coherent objective structure first, then introduce complexity deliberately.

### **Proposed generation pipeline**

**1. Adventure specification**

Seed, setting, objectives, difficulty, complexity

**2. Abstract dependency generation**

Locks, Keys, alternative routes, mandatory dependencies

**3. Pattern composition**

Transformations, Anti-Keys, competing resources, feedback

**4. Setting instantiation**

Items, Denizens, Locations, Knowledge, capabilities

**5. Spatial and dramatic placement**

Map topology, clues, pacing, encounters and escalating stakes

**6. Validation and repair**

Reachability, resource budgets, contradictions, failure states

**7. Simulated play**

Different Player strategies, RNG seeds and adverse decisions

**8. Qualified Adventure package**

Configuration, initial state, rules, clues and validation evidence

The generator should use a seeded PRNG so that each Adventure is reproducible given the seed, generator version and content-pack version.

## **Generation algorithm**

The initial implementation could be relatively straightforward.

```
def generate_adventure(seed, specification, setting):    rng = SeededRandom(seed)    adventure = generate_objectives(specification, rng)    expand_dependencies(adventure, specification, rng)    add_alternative_solutions(adventure, rng)    add_transformations(adventure, rng)    add_anti_keys(adventure, rng)    add_competing_resources(adventure, rng)    add_consequences(adventure, rng)    bind_setting_entities(adventure, setting, rng)    assign_locations(adventure, rng)    generate_clues(adventure, rng)    result = validate(adventure)    if not result.valid:        adventure = repair_or_reject(adventure, result, rng)    return adventure
```

This is architectural pseudocode. An actual implementation needs bounded generation attempts, explicit operator semantics, deterministic entity binding, and validation after every repair.

I would initially use JSON configuration files and an in-memory state model. SQLite is not necessary for proving this particular generator. Persistence for extended campaigns is a separate consideration.

# **8. Controlled combinatorial complexity**

The number of Locks is not an adequate measurement of Adventure complexity.

A 40-Lock linear Adventure may be cognitively simpler than a 10-Lock Adventure with shared resources, transformations, mutually exclusive outcomes and changing NPC dispositions.

Consider the following illustrative progression in generator sophistication:

1\. Linear

Independent Keys and Locks

2\. Branching

Alternative routes and solutions

3\. Compound

Multiple prerequisites and Anti-Keys

4\. Interdependent

Shared resources and conflicting objectives

5\. Dynamic

Feedback, transformations and changing world state

Dependencies

Alternatives

Interference

World evolution

Conceptual complexity profile, not measured gameplay data.

I would measure generated Adventures along several independent axes.

| Metric                  | Measures                                            |
| ----------------------- | --------------------------------------------------- |
| Dependency depth        | How many meaningful prerequisites must be resolved  |
| Dependency breadth      | How many parallel objectives exist                  |
| Solution multiplicity   | Number of materially different solutions            |
| Key reuse               | How often Items and capabilities remain useful      |
| Anti-Key density        | Frequency of adverse combinations                   |
| Interference            | Extent to which interactions affect one another     |
| Reversibility           | Ability to recover from decisions                   |
| State volatility        | How rapidly circumstances change                    |
| Information asymmetry   | Difference between Player Knowledge and world truth |
| Consequence persistence | Duration of the effects of decisions                |
| Decision significance   | Extent to which choices alter meaningful outcomes   |

The objective should be **high interaction density with relatively few entities**.

For example, introducing a torch that has six different context-dependent uses is often preferable to introducing six Items that each have exactly one use.

This is one of the strengths of Colossal Cave Adventure.

# **9. The role of the LLM**

The generator should work without an LLM. The LLM should enhance the experience rather than be required to maintain the integrity of the game state.

The division of responsibility would be:

| Responsibility                                | Authority                    |
| --------------------------------------------- | ---------------------------- |
| Establish initial dependencies                | Generator                    |
| Determine world truth                         | Runtime                      |
| Determine whether prerequisites are satisfied | Runtime                      |
| Resolve DXD Tests                             | Rules engine                 |
| Apply costs and consequences                  | Runtime                      |
| Present observable circumstances              | GM                           |
| Interpret Player intentions                   | GM                           |
| Provide characterization and dialogue         | GM                           |
| Introduce creative new interactions           | GM, subject to authorization |
| Maintain dramatic direction                   | GM                           |

There should be two modes of operation.

**Closed mode — AICCM-equivalent.** The complete interaction configuration is established before play. The GM cannot silently invent new mechanics, Keys or solutions.

**Open mode — AGE Narrative.** The GM can propose additional interactions derived from existing Items, Properties, Denizens and circumstances. The runtime validates and promotes accepted proposals into authoritative state.

This preserves a distinction between the authored-puzzle experience and the creative roleplaying experience.

The GM should not receive the complete hidden dependency graph merely because the runtime possesses it. Knowledge projections must distinguish what is true, what is observable, what the Pivoton knows, and what the GM is authorized to use for dramatic direction.

# **10. Application to Solo City**

Solo City is potentially one of the strongest applications for this research.

Its existing concepts already express many of these patterns: Hubs, Connectors, Local Access, Dedicated Features, persistent state, patron relationships, time-dependent access, hazards, surveillance and active processes.

| Solo City concept | Generalized equivalent                |
| ----------------- | ------------------------------------- |
| ACCESS            | Available affordance                  |
| HAZARD            | Conditional adverse interaction       |
| WATCHED           | Contextual Anti-Key or increased risk |
| Connector         | Spatial dependency                    |
| Local Access      | Contextual activation                 |
| Active Process    | Scheduled state transition            |
| Patron            | Relational Key provider               |
| Time-of-Day       | Temporal predicate                    |
| Technical Combat  | Conflict-resolution interaction       |
| Persistent state  | Authoritative Properties              |

Consider an illustrative Corom scenario:

### **Marketplace incident**

**Marketplace**

Merchant provides information about missing cargo.

**Harbor**

Cargo manifest provides evidence, but the compound is WATCHED.

**Citadel**

Present evidence to obtain authority.

**Smuggler**

Exchange evidence for covert access.

**Warehouse confrontation**

Different access methods change available allies, opposition, tactical circumstances and subsequent patron relationships.

Solo City could benefit from the generator during content development without adopting an elaborate digital runtime.

The generated dependencies could be compiled into its existing paragraphs, Map Access entries, cards, state entries and process instructions. Human-facing complexity would remain bounded by its existing design.

Conversely, Solo City provides a useful test of whether generated Adventures are comprehensible and manageable without an omniscient computer. Its constrained state and spatial model might expose unnecessary complexity in AGE Narrative's eventual implementation.

I would treat the exchange of ideas as bidirectional.

# **11. The most difficult problem: qualification**

Generating combinations is comparatively easy. Generating combinations that are logically coherent, discoverable, fair and enjoyable is difficult.

Several failure modes need to be addressed from the beginning.

| Failure mode            | Example                                                        | Safeguard                              |
| ----------------------- | -------------------------------------------------------------- | -------------------------------------- |
| Circular dependency     | Key is located behind its own Lock                             | Reachability analysis                  |
| Irrecoverable softlock  | Required Item destroyed without an observable terminal outcome | Recovery or explicit failure           |
| Resource contradiction  | Same consumable required twice                                 | Resource-aware state search            |
| Impossible conjunction  | Two mutually exclusive Properties required together            | Predicate consistency                  |
| Undiscoverable solution | Arbitrary magic word without a clue                            | Information-path validation            |
| False alternatives      | Two apparent solutions with identical costs and consequences   | Compare outcome states                 |
| Unfair Anti-Key         | Unknowable liability causes unavoidable death                  | Foreshadowing or recoverable discovery |
| Infinite exploitation   | Repeated transformations produce unlimited resources           | Cycle and economy analysis             |
| Unrealistic combination | Setting-incompatible Item performs arbitrary function          | Semantic binding constraints           |
| Narrative stagnation    | Player spends excessive time acquiring trivial prerequisites   | Dramatic significance constraints      |
| GM drift                | GM contradicts established state                               | Authoritative transition validation    |
| Probability bottleneck  | Mandatory sequence of exceptionally unlikely Tests             | Risk and recovery analysis             |

I would use bounded state-space search to establish at least one executable solution, followed by simulated play using different strategies. For stochastic interactions, one successful trace is insufficient; the validator must account for plausible failure branches and recovery opportunities.

The generator should produce a validation report alongside each Adventure.

More importantly, I would distinguish three separate qualifications:

| Qualification | Question                                     |
| ------------- | -------------------------------------------- |
| Mechanical    | Can this Adventure be played and resolved?   |
| Epistemic     | Can a Player reasonably discover what to do? |
| Experiential  | Is the resulting experience interesting?     |

A solver can help establish the first. It cannot independently establish the third.

# **12. Proposed development sequence**

I would initially establish this as a research effort, not immediately integrate it into the existing products.

| Phase | Deliverable                                                   |
| ----- | ------------------------------------------------------------- |
| 1     | Formal taxonomy of reusable interaction patterns              |
| 2     | Declarative interaction schema and predicate/effect operators |
| 3     | Representative AICCM-derived regression fixtures              |
| 4     | Seeded dependency and interaction generator                   |
| 5     | State-transition executor and bounded solver                  |
| 6     | Automated generation of 100–1,000 qualification scenarios     |
| 7     | Setting-specific entity catalogs and binding rules            |
| 8     | Simulated Player sessions without an LLM                      |
| 9     | AGE Narrative GM integration experiment                       |
| 10    | Solo City authored-content generation experiment              |
| 11    | Standalone AICCM-equivalent Adventures using other settings   |
| 12    | Human playtesting and experiential qualification              |

I would begin with small Adventures containing six to twelve significant Locks before attempting anything comparable to the 430-point Adventure.

The first experiment should compare linear, compound and interdependent scenarios while keeping the number of entities approximately constant. That would help determine whether interaction composition genuinely improves gameplay rather than merely increasing mechanical complexity.

# **13. Strategic implications for AGE**

This research may help address an existing weakness in AGE Narrative: the tendency for the GM to return to conservative investigation, consultation, negotiation and relatively low-significance problem-solving.

The generator could instead establish circumstances in which:

- A previously beneficial Item becomes a liability.
- An achievement creates a new threat.
- Two desirable objectives become mutually incompatible.
- An NPC's allegiance changes the viability of several solutions.
- Technical Combat produces lasting narrative consequences.
- A failed Test changes the Adventure rather than merely delaying progress.
- Knowledge discovered early becomes instrumental much later.
- Delaying action changes the available solutions.

The GM would then have a mechanically supported foundation for dramatic audacity, while continuing to focus the narrative upon the Pivoton.

This does not eliminate the need for dramatic direction. A complicated dependency system can still produce a tedious Adventure if its objectives are trivial.

## **Overall assessment**

**AICCM**

## **Very high**

Procedurally generated puzzle Adventures

**AGE Narrative**

## **Very high**

Persistent, emergent Adventure interactions

**Sarna Len**

## **High**

Exploration, magic and faction dependencies

**Fear!**

## **Very high**

Escalating hazards and Anti-Keys

**SH44SER**

## **High**

Technology, relationships and political dependencies

**Solo City**

## **High**

Stateful urban campaigns and authored content generation

Qualitative assessment of potential applicability, not empirical qualification.

I consider this one of the more promising experiments to derive from AICCM because it separates the structural intelligence of Adventure design from the creative intelligence of narrative presentation.

**The central hypothesis is that a sufficiently rich network of simple, composable interactions can produce complex Adventures without requiring correspondingly complex rules.**

If that hypothesis holds, the same generator could support deterministic interactive fiction, procedural roleplaying Adventures, solitaire gamebooks and LLM-directed experiences.

My recommendation is to preserve AICCM as the independent reference implementation, establish the generalized research within `age-simwar-runner`, and extract a reusable package only after the experiment demonstrates sufficient value.

The proposed terminology, 41-pattern taxonomy, architecture, and qualification sequence are my design decisions rather than established AGE specifications. I verified the AICCM research document, but have not requalified the current AGE or Solo City implementations against this proposal. No generator has yet been implemented, and no repositories have been modified.