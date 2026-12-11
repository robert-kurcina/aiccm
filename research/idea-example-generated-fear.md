# **Fear! — The Other Side of Low Water**

*Procedural Interaction Grammar experiment 001*

This Adventure takes place within the Fear! premise of interconnected Earth Frame Parallels, flawed Gates and hazardous cross-Earth interactions. It uses an original coastal location rather than modifying the established Boothbay Adventure.

The primary experiment is whether nine significant Locks can create a substantial horror Adventure through interconnected Properties, competing resources, alternative solutions and irreversible consequences.

## **1. Adventure specification**

| Parameter                 | Configuration                                |
| ------------------------- | -------------------------------------------- |
| Setting                   | Fear!                                        |
| Genre                     | Existential horror, survival, investigation  |
| Significant Locks         | 9                                            |
| Maximum dependency depth  | 4                                            |
| Alternative solutions     | 3 per Lock; 27 total                         |
| Anti-Key-bearing Locks    | 1 of 9 (11.1%)                               |
| Hazard severity           | High                                         |
| Irreversible consequences | Permitted                                    |
| Target length             | 24 Spotlights                                |
| Resolution                | Deterministic interactions and DXD Tests     |
| Narrative focus           | Pivoton                                      |
| Structure                 | Nonlinear, time-sensitive, multiple outcomes |

One Anti-Key-bearing Lock is the nearest whole-number implementation of the requested 15% across nine Locks. Other hazards arise through time, resource consumption and consequences rather than additional explicit Anti-Keys.

## **2. Premise**

In 1998, a coastal research station called Harrow Point ceased transmitting during an unusually low tide.

Its researchers had established intermittent communication and inorganic material exchange with an Earth Frame Parallel through a paired G-Shift Gate installation.

The corresponding station on the other Earth was apparently abandoned decades earlier.

Nevertheless, something there has begun responding.

Over the preceding forty-eight hours:

- Researchers have experienced identical nightmares involving an unfamiliar coastline.
- Equipment has appeared with serial numbers corresponding to machinery that has never been manufactured locally.
- Recorded transmissions contain conversations that have not occurred.
- Several personnel have suffered unexplained neurological injuries.
- The station's Gate apparatus has begun operating independently of its researchers.

The Pivoton arrives shortly before the installation enters a critical operating cycle.

There are four surviving researchers, one functioning emergency power system and evidence that the corresponding installation is actively responding to the local Gate.

The Pivoton's objectives are to survive, rescue personnel, preserve evidence where possible and prevent an escalating cross-Earth incident.

Neither flawless Gate operation nor safe transit of living tissue is assumed. The horror arises from the effects of the paired installations, not from treating the Gate as an unrestricted portal.

GM schematic — Harrow Point research station. Spatial relationships are illustrative; not a canonical Fear! location.

## **3. The nine significant Locks**

The Locks concern meaningful changes in Adventure state, not necessarily physical barriers.

| ID  | Lock                          | Desired outcome                      | Pattern composition                      |
| --- | ----------------------------- | ------------------------------------ | ---------------------------------------- |
| L01 | Inaccessible station controls | Control access established           | Direct, alternative, resource            |
| L02 | Unknown Gate behavior         | Paired Gate behavior identified      | Knowledge, contextual                    |
| L03 | Hazardous internal passage    | Safe-enough refuge route established | Spatial, alternative                     |
| L04 | Incoming anomalous exchange   | Incoming exchange interrupted        | Compound, transformative                 |
| L05 | Trapped researchers           | Researchers freed from refuge        | Compound, Anti-Key, relational           |
| L06 | Uncontrolled local apparatus  | Local energy feed isolated           | Compound, resource                       |
| L07 | Persistent Gate instability   | Gate exchange terminated             | Convergence, destructive, transformative |
| L08 | Stranded personnel            | Survivors transferred to muster area | Sequential, spatial, temporal            |
| L09 | Entrapment at Harrow Point    | Final withdrawal                     | Global convergence, terminal             |

The Locks fall into two broadly independent objective families: containment and rescue. Both converge upon final withdrawal.

Explicit Anti-Key-bearing Lock

Terminal Lock

All incoming dependencies are conjunctive (AND). Alternative methods exist inside each Lock.

The dependency graph deliberately does not dictate the sequence of play.

For instance, the Pivoton could prioritize the researchers while the Gate situation deteriorates, or prioritize containment while the researchers become increasingly endangered.

The Adventure rewards decisions about priorities, not merely finding the correct sequence of commands.

## **4. Initial state and significant entities**

The generator establishes a finite number of reusable entities.

| Entity              | Initial Properties                  | Potential functions          |
| ------------------- | ----------------------------------- | ---------------------------- |
| Pivoton             | Alive, outside restricted station   | Principal Actor              |
| Portable power pack | Two usable charges                  | Operate emergency equipment  |
| Survey receiver     | Active, portable                    | Gate investigation; Anti-Key |
| Maintenance records | Available at external service kiosk | Knowledge                    |
| Control station     | Restricted                          | Access to apparatus controls |
| Paired Gate         | Active, flawed, unstable            | Primary threat               |
| Research archive    | Intact                              | Evidence                     |
| Refuge              | Occupied, isolated                  | Rescue objective             |
| Four researchers    | Alive, trapped                      | Knowledge, rescue, witnesses |
| Emergency transport | Available                           | Withdrawal                   |
| Intercom            | Operational                         | Communication and Knowledge  |

The portable power pack is especially important. Seven different Locks can potentially benefit from it, but only two charges are available.

The receiver is the principal contextual Key/Anti-Key relationship.

### **The survey receiver**

Key — L02

Identifies the corresponding Gate's behavior through anomalous signal patterns.

Anti-Key — L05

While active, interferes with the refuge's protective field and prevents safe extraction.

**Transformation:** Switch receiver off.

The same Item changes functional role without changing its identity.

The player may discover the receiver's adverse effect through observation. The system does not need to label it an Anti-Key during gameplay.

## **5. Interaction library — 27 alternative solutions**

Each Lock has three mechanically different solutions. The differences concern expenditure, risk, time, evidence preservation and consequences.

For this experiment:

- **T** represents one unit of significant Adventure time, not a fixed duration in minutes.
- **E** represents one charge from the portable power pack.
- Proposed DXD Tests use the appropriate Attribute, Skill and Trait, with TNs calibrated against the actual Pivoton.
- A failed Test can consume time, cause injury or change circumstances rather than simply invite another attempt.

The following is GM-facing information.

### **L01 — Establish control access**

The station's automated security system refuses access.

| Solution                             | Cost    | Consequence                                     |
| ------------------------------------ | ------- | ----------------------------------------------- |
| A. Power the emergency access system | 1T + 1E | Access without damaging equipment               |
| B. Use maintenance bypass            | 2T      | Equipment remains intact                        |
| C. Force entry                       | 1T      | Damage and audible disturbance; possible injury |

**Clues:** Emergency access socket, maintenance instructions at the service kiosk, damaged door frame.

**Effect:** `control_access = true`

**Patterns:** P01, P04, P18, C04.

### **L02 — Identify paired Gate behavior**

The Pivoton must determine what is sustaining the anomalous exchange.

| Solution                                 | Cost | Consequence                                    |
| ---------------------------------------- | ---- | ---------------------------------------------- |
| A. Use active survey receiver            | 1T   | Direct observations of anomalous signals       |
| B. Examine research records              | 2T   | Historical and technical evidence              |
| C. Interview researcher through intercom | 1T   | Essential Knowledge, but limited corroboration |

**Clues:** Repeated receiver interference, annotated research records, frightened researcher responding to emergency communications.

**Effect:** `gate_behavior_known = true`

**Patterns:** P07, P08, P09, C03.

The resulting Knowledge is subsequently used for both L04 and L06.

### **L03 — Establish a refuge route**

The station's internal passages have become hazardous.

| Solution                                | Cost    | Consequence                          |
| --------------------------------------- | ------- | ------------------------------------ |
| A. Operate powered protective shutters  | 1T + 1E | Relatively protected route           |
| B. Use maintenance passage              | 2T      | Slower but avoids direct exposure    |
| C. Traverse exposed observation gallery | 1T      | Neurological exposure or injury risk |

**Clues:** Evacuation schematic, emergency shutter indicators, distortion visible through the observation gallery.

**Effect:** `refuge_route = true`

**Patterns:** P04, P12, P15, C04.

### **L04 — Interrupt anomalous exchange**

An inorganic exchange mechanism is introducing anomalous objects and signals into the station.

**Prerequisites:** L01 + L02.

| Solution                                      | Cost    | Consequence                                                   |
| --------------------------------------------- | ------- | ------------------------------------------------------------- |
| A. Operate emergency suppression controller   | 1T + 1E | Preserves the exchange instrumentation                        |
| B. Interrupt exchange through manual controls | 2T      | Preserves equipment but consumes time                         |
| C. Destroy local coupling instrument          | 1T      | Permanently loses that instrument and its diagnostic evidence |

**Clues:** Exchange activity corresponds to abnormal signals; researchers identify the coupling instrument as essential to incoming exchange.

**Effect:** `incoming_exchange = interrupted`

**Patterns:** P03, P16, P25, C02.

Interrupting the exchange does not permanently terminate the Gate. The local apparatus remains dangerous.

### **L05 — Free the trapped researchers**

The emergency refuge contains four researchers. Its protective system is vulnerable to interference from the survey receiver.

**Prerequisites:** L01 + L03 + inactive survey receiver.

| Solution                                  | Cost    | Consequence                             |
| ----------------------------------------- | ------- | --------------------------------------- |
| A. Operate emergency extraction equipment | 1T + 1E | Best protection for injured researchers |
| B. Individually assist researchers        | 2T      | Conserves energy but consumes time      |
| C. Perform emergency physical extraction  | 1T      | Risk of aggravating existing injuries   |

**Clues:** When the Pivoton approaches with the active receiver, the refuge protection flickers and researchers experience distress. A researcher calls out that the interference intensifies whenever the receiver is operating.

**Effect:** `researchers_freed = true`

**Patterns:** P02, P03, P05, P11, C02.

The Anti-Key does not disappear merely because the Pivoton succeeds at a Test. The relevant Property must change.

```
Survey receiver.active = true
    → Safe extraction blocked

Switch off survey receiver
    → Survey receiver.active = false
    → Extraction becomes available
```

Switching off the receiver costs 1T in this model, including recognizing the problem and securing the receiver. It does not require relinquishing the Item.

This is the Fear! equivalent of AICCM's black rod and bird interaction.

### **L06 — Isolate the local apparatus**

The Gate's independent operating system continues supplying energy to the unstable apparatus.

**Prerequisites:** L01 + L02.

| Solution                                    | Cost    | Consequence                                          |
| ------------------------------------------- | ------- | ---------------------------------------------------- |
| A. Operate independent isolation controller | 1T + 1E | Preserves local instrumentation                      |
| B. Perform manual isolation                 | 2T      | Preserves equipment but delays other objectives      |
| C. Activate emergency destructive shutdown  | 1T      | Permanently damages local diagnostic instrumentation |

**Clues:** Control schematic, abnormal energy indicators, continuing operation after incoming exchange stops.

**Effect:** `local_energy_feed = isolated`

**Patterns:** P03, P18, P25, C02.

The portable pack remains usable after local energy isolation because it is independent of station power.

### **L07 — Terminate the Gate exchange**

Both the incoming exchange and local energy feed must be addressed before the remaining unstable interaction can be terminated.

**Prerequisites:** L04 + L06.

| Solution                        | Cost    | Consequence                                                        |
| ------------------------------- | ------- | ------------------------------------------------------------------ |
| A. Controlled termination       | 1T + 1E | Preserves as much of the installation as previous decisions permit |
| B. Manual mechanical decoupling | 2T      | Disables the Gate without requiring portable energy                |
| C. Sacrificial termination      | 1T      | Permanently destroys the local Gate installation                   |

**Clues:** Residual phenomena persist after both preceding interventions. Research notes describe an emergency termination procedure.

**Effect:** `gate_exchange = terminated`

**Patterns:** P03, P16, P25, C02, C09.

Termination prevents further escalation from this installation. It does not reverse injuries, restore destroyed equipment or resolve the nature of the corresponding station.

### **L08 — Transfer survivors to the muster area**

Freeing the researchers is insufficient. They must be removed from the hazardous interior.

**Prerequisites:** L05 + L03.

| Solution                                       | Cost    | Consequence                        |
| ---------------------------------------------- | ------- | ---------------------------------- |
| A. Operate powered evacuation cart             | 1T + 1E | Protects injured personnel         |
| B. Escort survivors through protected passages | 2T      | Slower and less hazardous          |
| C. Use exposed emergency shortcut              | 1T      | Increased injury and exposure risk |

**Clues:** Injured researchers cannot leave independently; evacuation diagram identifies a common muster area.

**Effect:** `survivors_at_muster = true`

**Patterns:** P12, P15, P18, C01.

The three methods established at L03 all connect to the same refuge and muster network, so the later alternatives are not dependent on a particular L03 solution.

### **L09 — Final withdrawal**

The Pivoton and remaining researchers must escape the station's immediate danger zone.

**Prerequisites for full objective completion:** L07 + L08.

| Solution                          | Cost    | Consequence                                       |
| --------------------------------- | ------- | ------------------------------------------------- |
| A. Depart aboard emergency launch | 1T + 1E | Rapid withdrawal; emergency power expended        |
| B. Withdraw along service road    | 2T      | Allows transport of additional surviving evidence |
| C. Reach external rescue point    | 1T      | Requires abandoning most bulky equipment          |

**Clues:** Evacuation diagram, emergency launch at jetty, marked external rescue point.

**Effect:** `withdrawal_complete = true`

**Patterns:** P04, P18, C12, C13.

All three solutions produce withdrawal, but they do not necessarily produce equivalent Adventure outcomes.

## **6. Competing resources**

The portable power pack has eight possible uses across the nine Locks. Only two charges are available.

### **Allocate emergency power**

Select up to two uses.

# **0 / 2 charges unallocated**

L01 — Control access

1E

L03 — Protective shutters

1E

L04 — Exchange suppression

1E

L05 — Researcher extraction

1E

L06 — Energy isolation

1E

L07 — Gate termination

1E

L08 — Survivor transfer

1E

L09 — Emergency launch

1E

Selected methods have a base duration of 1T each. All remaining Locks must be addressed through unpowered alternatives. This control illustrates allocation only; it does not execute the Adventure.Reset allocation

This introduces a nonlocal relationship between the Locks.

Using power to enter the station might subsequently force the Pivoton to abandon injured researchers, sacrifice equipment or accept greater personal risk.

The power pack is not eight different Keys. It is one reusable resource with eight potential applications and two available expenditures.

Even if the individual puzzles are simple, the combination creates substantial decision complexity.

# **7. Autonomous escalation**

The horror should not wait indefinitely for the Pivoton to solve each Lock.

The station has an Active Process that advances with significant Actions and failed attempts.

### **Harrow Point escalation clock**

0–5T

**Manifestation**

Nightmares, abnormal recordings and anomalous material exchange.

6T

**Evidence loss**

If L04 remains unresolved, the anomalous exchange irreversibly corrupts the principal research archive.

10T

**Refuge failure**

If L05 remains unresolved, one researcher dies.

14T

**Major incident**

If L07 remains unresolved, the anomalous effects extend beyond the station, permanently affecting nearby infrastructure.

15T

**Terminal deadline**

If L09 remains unresolved, the modeled mission terminates in failure.

These events apply conditionally. Completing L04 before its threshold prevents archive corruption from the scheduled event, but does not restore evidence destroyed through the Pivoton's earlier Actions.

An Action completing exactly at a threshold takes effect before that threshold's scheduled consequence. An Action that extends across the threshold does not retroactively prevent it.

These escalation events are especially useful because they allow partial success.

The Pivoton might save the world from a larger incident while failing to save everyone at Harrow Point. Alternatively, the Pivoton might rescue the researchers while allowing the wider incident to begin.

The system therefore distinguishes **objective completion from outcome quality**.

# **8. Combinations of patterns**

The significant gameplay emerges from interactions between the nine Locks, rather than their isolated implementations.

| Combination        | Emergent gameplay                                                                            |
| ------------------ | -------------------------------------------------------------------------------------------- |
| L01 + L05 + L07    | Spending power to enter competes with protecting researchers and safely terminating the Gate |
| L02 + L05          | An investigative Key becomes a rescue Anti-Key                                               |
| L02 + L04 + L06    | One piece of Knowledge enables multiple independent interventions                            |
| L04 + Clock        | Delaying containment risks irreversible evidence loss                                        |
| L05 + Clock        | Delaying rescue risks death                                                                  |
| L04 + L06 + L07    | Two independent interventions converge upon a more significant outcome                       |
| L05 + L08          | Rescuing researchers creates a subsequent responsibility                                     |
| L07 + L08 + L09    | Containment and rescue converge upon terminal resolution                                     |
| L04C + L06C + L07A | Successful controlled termination cannot restore previously destroyed evidence               |
| L05C + L08C        | Successive hazardous extraction methods can compound injuries                                |
| Power pack + Clock | Scarcity forces a choice between expenditure, delay and increased risk                       |

These combinations were deliberately established through shared Properties and resources. They do not require eleven additional bespoke rules.

That is an important test of the Procedural Interaction Grammar.

# **9. Example Pivoton experience**

The following illustrates how a GM might present selected moments without exposing the underlying dependency graph.

These are illustrative narrative excerpts, not a transcript of an actual Player session.

Spotlight 01 — Arrival

The emergency telephone outside Harrow Point is ringing.

Beyond the security fence, the research station stands against the grey Atlantic. Every window on the western side of the building has been covered from within.

You lift the receiver.

A woman's voice says, "Before you come inside, I need you to tell me something. What year is it?"

You answer.

There is a long silence.

"Good. You're from here."

Behind her voice, you hear someone else answering the same question.

Later Spotlight — The survey receiver

The survey receiver begins clicking as you approach the refuge.

Behind the observation window, four people are crowded against the far wall. One is lying on a stretcher.

With each click, the fluorescent lights inside the refuge dim.

The man nearest the window notices the instrument in your hand. His expression changes.

"Turn that off!"

The woman on the stretcher begins convulsing.

"For God's sake, turn it off!"

Later Spotlight — The corresponding station

The monitor shows the control room.

Not this control room.

The same furniture occupies different positions. The walls are stained. The ceiling has partially collapsed.

There is a handwritten message on the far wall, positioned so that the camera can read it.

**WE HAVE BEEN WAITING FOR YOU TO TURN IT OFF.**

The transmission changes.

The message is gone.

A new one appears.

**NOT YET.**

Later Spotlight — The decision

You have one charge remaining.

The controlled termination procedure requires it. Without that charge, you will have to disable the installation manually or destroy it.

Through the intercom, the researcher tells you that the injured woman cannot walk.

The emergency extraction equipment also requires power.

Something strikes the laboratory observation window from the equipment side. The glass flexes.

You cannot do both with the remaining charge.

The last Spotlight is particularly significant. The GM did not need to invent an arbitrary dilemma. It emerged from the existing state, resource allocation, established Locks and autonomous escalation.

The GM's creative responsibility is to make the consequences emotionally and dramatically compelling.

# **10. Executable interaction representation**

For implementation, I would use a common declarative schema rather than specific code for each puzzle.

For example, L05 could be represented as follows:

```

{
  "id": "L05",
  "name": "Free the researchers",
  "patterns": [
    "P02",
    "P03",
    "P05",
    "C02"
  ],
  "requires": {
    "all": [
      { "completed": "L01" },
      { "completed": "L03" },
      {
        "eq": [
          "survey_receiver.active",
          false
        ]
      }
    ]
  },
  "alternatives": [
    {
      "id": "L05A",
      "action": "Powered extraction",
      "cost": {
        "time": 1,
        "energy": 1
      },
      "resolution": "emergency_equipment"
    },
    {
      "id": "L05B",
      "action": "Assisted evacuation",
      "cost": {
        "time": 2,
        "energy": 0
      },
      "resolution": "assisted_movement"
    },
    {
      "id": "L05C",
      "action": "Emergency extraction",
      "cost": {
        "time": 1,
        "energy": 0
      },
      "resolution": "dxd_test",
      "failure_effect": "injury_or_delay"
    }
  ],
  "on_success": [
    {
      "set": [
        "researchers.freed",
        true
      ]
    },
    {
      "complete": "L05"
    }
  ],
  "on_blocked": {
    "survey_receiver.active": {
      "observation": "Refuge protection flickers."
    }
  }
}

```

The escalation process would be a separate declaration.

```

{
  "id": "harrow_point_escalation",
  "trigger": {
    "clock_reaches": 10
  },
  "requires": {
    "not": {
      "completed": "L05"
    }
  },
  "effects": [
    {
      "decrement": [
        "researchers.alive_count",
        1
      ]
    },
    {
      "set": [
        "refuge.integrity",
        "failed"
      ]
    }
  ],
  "irreversible": true,
  "repeat": false
}

```

This separation permits the same escalation mechanism to act upon many different Locks without embedding special-purpose code into each one.

The schema is illustrative and has not been integrated with the AGE runtime.

# **11. Worked solution**

I implemented a small in-memory state-transition model in Python to verify the abstract dependencies, resource budget and escalation clock.

The following is one mechanically valid solution found within that model.

It is not necessarily the optimal narrative solution.

### **Adventure progression**

Unpowered Action

Power expenditure

Escalation threshold

| Completed Action                   | Clock | Energy remaining |
| ---------------------------------- | ----- | ---------------- |
| Initial state                      | 0T    | 2                |
| L01C — Force entry                 | 1T    | 2                |
| L02A — Use receiver                | 2T    | 2                |
| L04B — Manually interrupt exchange | 4T    | 2                |
| L06C — Destructive shutdown        | 5T    | 2                |
| L07A — Controlled termination      | 6T    | 1                |
| L03B — Maintenance passage         | 8T    | 1                |
| Switch off receiver                | 9T    | 1                |
| L05A — Powered extraction          | 10T   | 0                |
| L08C — Emergency shortcut          | 11T   | 0                |
| L09B — Service road                | 13T   | 0                |

### **Resulting Adventure state**

Locks resolved

# **9 / 9**

Time remaining

# **2T**

Energy remaining

# **0 / 2**

Gate exchange terminated

All scheduled researcher deaths prevented

Scheduled archive corruption prevented

Major incident prevented

Local diagnostic equipment preserved

All exposure risks avoided

This trace is conditional upon successful Action resolution. The modeled Player still sacrifices equipment and incurs exposure risks.

The result is a successful but imperfect Adventure.

The generator has produced a situation where completing every objective does not mean avoiding every adverse consequence.

# **12. Validation assessment**

## **Mechanical validation**

I performed bounded state-space enumeration using:

- A nine-bit Lock completion mask.
- A clock from 0T through 15T.
- Zero to two remaining energy charges.
- The receiver's active or inactive state.
- Three irreversible scheduled-consequence flags.

The search evaluated legal Action orderings and all 27 proposed solution methods.

I performed a second enumeration permitting one-unit delays representing failed attempts or hesitation.

### **Executed abstract-model validation**

Reachable states, successful Actions only

# **813**

Reachable states, delays permitted

# **2,129**

Methods appearing on successful routes

# **27/27**

Distinct completion states

# **54**

Completion states by scheduled consequences

18 without scheduled losses

36 with scheduled losses

Distinct abstract states, not probabilities or counts of unique narrative playthroughs. Method-specific injuries and equipment destruction are not included in these figures.

| Qualification criterion                                   | Result                        |
| --------------------------------------------------------- | ----------------------------- |
| Exactly nine significant Locks                            | Pass                          |
| Maximum dependency depth of four                          | Pass                          |
| Three solutions per Lock                                  | Pass                          |
| All 27 methods occur on at least one successful route     | Pass                          |
| All 27 methods occur on a route avoiding scheduled losses | Pass                          |
| Resource constraints enforced                             | Pass                          |
| Anti-Key enforced                                         | Pass                          |
| Circular dependencies                                     | None in modeled configuration |
| Earliest possible completion                              | 10T                           |
| Completion before deadline                                | Demonstrated                  |
| Scheduled irreversible consequences                       | Demonstrated                  |
| Timeout failure states                                    | Demonstrated                  |
| Actual DXD resolution                                     | Not tested                    |
| Spatial traversal                                         | Abstracted                    |
| Fear! canon compliance                                    | Provisional                   |
| Human experiential qualification                          | Pending                       |

The validation establishes that the dependency skeleton is executable. It does not establish that every fully instantiated Adventure Action is mechanically or narratively valid.

## **An important discovered property**

Avoiding every C-method while also avoiding scheduled losses is impossible under the current time and energy budget.

Eight Locks offer a powered A-method costing 1T or an unpowered B-method costing 2T. With only two energy charges, the minimum duration without using C-methods is:

\\[ (2\times1)+(6\times2)+1+1=16T \\]

The final two terms represent L02 and switching off the receiver.

The deadline is 15T.

Therefore, the Pivoton must accept at least one C-method, with its associated damage, exposure risk, incomplete corroboration or sacrifice.

This is a desirable property for this particular horror Adventure. A Player cannot solve every problem conservatively and expect an unqualified victory.

However, the current fastest C-methods could become dominant strategies if their consequences are insufficiently severe. That is a balancing issue requiring actual DXD resolution and playtesting.

## **Epistemic validation**

Each Lock has at least one intended clue, and the principal Anti-Key has direct observable feedback.

| Requirement                      | Assessment                        |
| -------------------------------- | --------------------------------- |
| Knowledge obtainable before use  | Satisfied by design               |
| Anti-Key discoverable            | Satisfied by design               |
| Time pressure foreshadowed       | Requires explicit GM presentation |
| Consequences understandable      | Partially satisfied               |
| Alternative methods discoverable | Not yet independently tested      |
| Unanticipated Player solutions   | Not tested                        |

The clock should be communicated through observations, warnings and deteriorating circumstances. The Player need not receive exact numeric thresholds unless playing a more explicitly mechanical AICCM-style adaptation.

# **13. How the generator could produce this Adventure**

The generation manifest could be considerably smaller than the resulting Adventure.

```
seed: 20261211001
setting: fear

structure:
  significant_locks: 9
  maximum_depth: 4
  alternatives_per_lock: 3
  anti_key_locks: 1

composition:
  convergence: required
  parallel_objectives: 2
  shared_resource_pools: 1
  contextual_key_reversal: 1
  autonomous_escalation: required
  irreversible_consequences: permitted

pacing:
  target_spotlights: 24
  hazard_severity: high
  deadline: 15

qualification:
  require_reachable_completion: true
  require_viable_alternatives: true
  require_discoverable_anti_keys: true
  allow_partial_success: true
```

The generator could establish the underlying structure before selecting the particular Fear! entities.

### **Abstract pattern → Setting implementation**

| Abstract                 | Fear! instantiation                     |
| ------------------------ | --------------------------------------- |
| Objective A              | Contain Gate incident                   |
| Objective B              | Rescue researchers                      |
| Shared consumable        | Portable power pack                     |
| Contextual Key           | Survey receiver                         |
| Anti-Key state           | Receiver active near refuge             |
| Autonomous Process       | Gate instability                        |
| Irreversible consequence | Death or evidence destruction           |
| Terminal convergence     | Withdrawal after containment and rescue |

The same manifest structure could produce substantially different Adventures by varying the setting bindings, shared resources, objective families, contextual Keys and escalation mechanisms.

# **14. Critical assessment of the experiment**

There are several weaknesses in this first design that inform how I would proceed.

| Weakness                                                            | Proposed improvement                                                          |
| ------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Alternatives frequently follow a powered, slow or dangerous pattern | Introduce social, informational, transformational and opportunistic solutions |
| All nine Locks are mandatory for modeled completion                 | Add optional objectives and alternative terminal states                       |
| Locks are predominantly resolved once                               | Introduce reversible Locks and recurring problems                             |
| NPCs are mostly passive                                             | Give Major NPCs motivations, agency and conflicting objectives                |
| Anti-Key complexity is low                                          | Generate more context-sensitive Key reversals in subsequent experiments       |
| Time pressure dominates other resources                             | Introduce competing relationships, equipment integrity and Knowledge          |
| Spatial movement is abstracted                                      | Add location-aware reachability and movement costs                            |
| Most dependencies converge toward one ending                        | Generate materially different resolutions and persistent aftermaths           |

In particular, I would add an explicit emergency-abort interaction in the next version. The Pivoton should be permitted to escape without containing the Gate or rescuing everyone, with corresponding consequences. The current executable model recognizes full-objective completion and timeout failure, but does not implement this separate partial-retreat branch.

A sophisticated AGE Narrative Adventure should not require the Pivoton to behave heroically.

## **What I think this establishes**

The experiment demonstrates that nine Locks, twenty-seven solution methods, one explicit Anti-Key, one shared consumable resource and three autonomous escalation events can produce a mechanically nontrivial Adventure.

Significant Locks

# **9**

Alternative methods

# **27**

Maximum dependency depth

# **4**

Reachable states with delays

# **2,129**

Most importantly, the Adventure contains mechanically supported opportunities for horror, sacrifice, dramatic escalation, meaningful decisions and irreversible consequences.

These circumstances do not depend upon the GM spontaneously deciding to introduce them.

**That is the strongest potential contribution of the Procedural Interaction Grammar to AGE Narrative.** It provides a foundation for dramatic circumstances while leaving the GM considerable freedom to interpret and present them.

For AICCM-equivalent games, the same configuration could be exposed through a more constrained parser. For Solo City, it could be compiled into Locations, Access entries, paragraph references and Active Processes.

The next useful research experiment would be to generate several hundred abstract Adventures with these same parameters, evaluate their mechanical properties, and select structurally dissimilar instances for actual GM-directed play.

Harrow Point, its date, apparatus, researchers, numerical costs and specific Gate manifestations are original experimental content, not established Fear! canon. I manually authored this scenario and programmatically validated its abstract model; an automated generator has not yet been implemented. No repositories were modified.