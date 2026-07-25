# Operating Model

## Three linked flows

### Portfolio flow

```text
Funnel -> Reviewing -> Analyzing -> Portfolio Backlog -> Implementing -> Validating -> Done
```

This flow governs investment, priority, capacity, and expected outcomes.

### Delivery flow

```text
Backlog -> Ready -> In Progress -> Code Complete -> Integrating -> Staged -> Released -> Measuring -> Done
```

This flow governs a Feature, Story, Enabler, Defect, or Improvement.

### Technical promotion flow

```text
Contributor PR -> intake -> development -> staging -> main
```

This flow governs a specific isolated code change and its accumulated evidence.

## Why the flows are separate

A planning state is not proof that code is safe. A passing test is not proof that work is valuable. Combining both into one status field creates ambiguous queues and weak automation.

## Change promotion invariant

One original accepted change maps to one squash commit and one promotion PR per tier. Whole-branch promotion is prohibited as the standard path because it combines unrelated failure domains.

## Planning interval

The default PI lasts eight weeks and contains four two-week iterations. Releases remain continuous. PI Planning establishes objectives, dependencies, capacity allocation, and risks; it does not create a release freeze.

## System demos

Every iteration should demonstrate integrated behavior from a production-like environment. Evidence should include the deployed commit, test results, security result, performance delta, observability, and rollback state.

## Inspect and Adapt

At the end of each PI:

1. Evaluate PI objectives and outcomes.
2. Review flow, quality, security, and cost metrics.
3. Select one to three systemic constraints.
4. Create measurable Improvement issues.
5. Reserve explicit capacity in the next PI.
