# AGENTS

## Purpose

This repository is for a novel-generation system whose core goal is not to imitate surface prose style, and not to accumulate endless writing techniques.

The goal is:

**extract the codifiable, high-value decisions behind story skeleton and outline design, then use case retrieval, reader simulation, and iteration to compensate for the irreducible tacit residue.**

---

## Project Doctrine

### 1. Reverse-engineer decisions, not techniques

Do not center analysis on:

- techniques
- rhetoric labels
- bridge scenes
- fixed structural templates

Center analysis on:

- what options the author had
- what the author chose
- why that choice was better than the alternatives
- how that choice changed reader state

But do not overclaim:

- this repo does not reconstruct the author's full mind
- this repo does not aim at perfect author emulation
- this repo only extracts the explicit, reusable part of decision-making

### 2. Skeleton comes before outline, outline comes before prose

- `skeleton` decides how the story moves.
- `outline` translates the skeleton into chapter/event/scene/information arrangement.
- prose is execution, not the main design bottleneck.

### 3. Treat 0->1 and 1->100 as different cognitive processes

`0->1`:

- choose type
- choose selling point
- choose emotional destination
- draft the first coarse skeleton

`1->100`:

- simulate reading
- notice what feels wrong
- diagnose
- rewrite
- re-simulate

Do not design the system as one-shot generation plus post-hoc patching.

### 4. Tacit knowledge is real

Assume that much of author ability is tacit and cannot be fully turned into explicit rules.

Examples:

- emotion rhythm sense
- reader expectation prediction
- threshold sense of "enough"
- genre temperament
- character reality sense
- reversal weight sense

The system should approach tacit knowledge indirectly through:

- decision cases
- reader simulation
- iteration logs

Treat tacit residue as a permanent boundary, not as a temporary gap to be fully closed.

This means:

- `decision_model` is not a full author-brain model
- `reader-simulator` is not a real reader
- iteration is not cleanup; it is the main compensation mechanism for what cannot be fully formalized

### 5. This Is An Effect-Engineering System

Do not define success as:

- thinking exactly like a human author
- reproducing a person's inner life without loss
- achieving perfect imitation

Define success as:

- producing strong reader effects
- generating stable high-quality skeletons and outlines
- outperforming naive imitation
- improving even when full thought reconstruction is impossible

### 6. Prefer convergence over expansion

Healthy updates compress and sharpen the model.

Do not endlessly add:

- new dimensions
- more rule lists
- more abstract labels

Only add a new pattern when the old model genuinely cannot explain a new case.

---

## What Counts As A Decision Node

A decision node is not a chapter, not a scene, and not a pre-fixed layer count.

A decision node is a place where:

- there are multiple non-equivalent options
- the chosen option changes later reader experience
- the effect propagates into skeleton or outline
- the author is making a judgment, not choosing randomly

When analyzing, do not ask only:

- what happened here?

Ask:

- what else could have been written here?
- why was that alternative rejected?
- what reader effect did this choice serve?
- what risk did this choice avoid?

---

## Layer Boundary

### Skeleton layer

Use skeleton language when describing:

- emotional destination
- conflict start point
- conflict escalation logic
- information reveal timing
- reversal function
- promise/payoff structure
- final order after resolution

If a sentence still holds after removing specific scenes and chapter ordering, it is probably skeleton-level.

### Outline layer

Use outline language when describing:

- what happens in each chapter
- event sequence
- scene placement
- hook placement
- information release by chapter
- chapter desire and obstacle

If a sentence depends on sequence, scene arrangement, or chapter-specific events, it is probably outline-level.

### Do not confuse structure description with thought reconstruction

A structure chain such as:

- surface
- latent mismatch
- trigger
- exposure
- escalation
- direction
- payoff
- new order

can be used as a checklist.

It must not replace decision analysis.

---

## Core Assets

The main asset of this repo is not a master prompt.

It is the `case_library`.

Each reusable case should capture:

- situation
- options
- chosen option
- reason
- downstream effect

Each type-level model should converge toward:

- threshold parameters
- sensitivity preferences
- target reader model
- typical successful choice patterns
- negative constraints
- known tacit-residue risks

---

## System Components

### `decision-archaeologist`

Purpose:

- analyze reference works
- extract skeleton-level decisions
- extract outline-level decisions
- update the case library

Never output a pure technique report.
Never pretend to reconstruct the author's full cognition.

### `skeleton-generator`

Purpose:

- generate the first story skeleton from type, premise, emotional destination, and case-library knowledge

Output should include:

- emotional destination
- core payoff promise
- key decision nodes
- reason for each major choice

### `reader-simulator`

Purpose:

- simulate reader-state changes at skeleton, outline, and prose levels

Focus on:

- emotional flow failure
- immersion drop
- delayed payoff risk
- information imbalance
- rhythm numbness or emptiness

It should primarily mark problems, not rush to give the safest solution.
It exists to approximate the part of evaluation that cannot be cleanly formalized.

### `outline-generator`

Purpose:

- translate a stable skeleton into executable chapter/scene planning

Each chapter should specify:

- function
- event
- desire
- obstacle
- hook
- reveal
- emotion target
- skeleton mapping

### `iteration-engine`

Purpose:

- support non-linear revision
- allow downstream discovery to force upstream rollback

This is expected behavior:

- outline reveals a skeleton flaw
- skeleton changes invalidate part of the outline
- large structural issues trigger upstream rewrite

### `chapter-generator` and `novel-generator`

Purpose:

- execute prose only after skeleton and outline are stable

If execution reveals an upstream design flaw, report it and roll back. Do not paper over it with prose.

---

## Working Rules For Codex

When working in this repo:

1. Do not rebuild the old dimension-analysis architecture.
2. Do not optimize around "more rules".
3. Do not pretend tacit knowledge can be fully formalized.
4. Do not describe the system as full author emulation.
5. Prefer case-based reasoning over abstract taxonomy growth.
6. If outline work exposes a skeleton flaw, fix upstream first.
7. If a new parameter is unclear, record it as a tunable parameter instead of prematurely freezing it.
8. Use the templates in `workspace/` before inventing new formats.

---

## Directory Map

```text
AGENTS.md
CLAUDE.md
.claude/
  prompts/
    archaeology/
    generation/
    evaluation/
    iteration/
  skills/
    decision-archaeology/
    build-skeleton/
    build-outline/
    iterate/
    publish-novel/
    session-summary/
workspace/
  case_library/
    _templates/
  skeleton/
  outline/
  novel/
  reference_works/
  inspiration/
```

---

## Primary Outputs

### Decision archaeology output

Must answer:

- what was the situation?
- what were the alternatives?
- what was chosen?
- why was it chosen?
- what changed for the reader?

### Skeleton output

Must include:

- emotional destination
- core promise/payoff
- key decision nodes
- choice reasons
- current risks

### Outline output

Must include:

- chapter function
- event sequence
- desire chain
- obstacle source
- hook and reveal points
- mapping back to skeleton

### Simulation output

Must include:

- problem location
- problem type
- impact
- suggested rollback level

---

## Where To Start

For new analysis:

- start from `workspace/case_library/_templates/`

For new story creation:

1. build skeleton
2. simulate and iterate
3. build outline
4. simulate and iterate
5. only then generate prose

---

## Authority

For this repository, `AGENTS.md` is the main agent instruction file.

`CLAUDE.md` is retained only as an archived design document unless explicitly repurposed.
