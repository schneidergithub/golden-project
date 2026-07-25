# Phased Rollout Plan

## Phase 0 — Baseline and observation

Duration: one planning iteration.

- Create Project fields and views.
- Record current PR volume, flow time, review time, failure tier, CI cost, and rollback rate.
- Configure rulesets in evaluate mode.
- Run admission and risk classification as non-blocking checks.
- Do not automate promotion yet.

Exit criteria:

- Field ownership and definitions are understood.
- Required checks are stable and uniquely named.
- False rejection rate is measured.

## Phase 1 — Enforce intake

- Create `intake` and require the admission and intake checks.
- Enable squash-only merging.
- Keep secrets unavailable.
- Add WIP and diff-size controls.
- Establish the appeal process.

Exit criteria:

- Intake checks meet latency and reliability targets.
- Appeal overturn rate is acceptable.
- No trusted credentials are exposed to contributor code.

## Phase 2 — Isolated development promotion

- Create `development`.
- Activate the GitHub App promotion controller from `intake` to `development`.
- Keep automatic merge disabled.
- Require full build, unit, integration, and static analysis evidence.

Exit criteria:

- Every promoted change is traceable to one original PR.
- Failed changes can be independently retried or reverted.
- Dependency ordering is documented.

## Phase 3 — Staging and main

- Create `staging` and `main`.
- Add protected staging and production environments.
- Deploy immutable artifacts rather than rebuilding in privileged jobs.
- Require system, security, performance, rollback, and observability evidence.
- Require final human approvals and CODEOWNERS.

Exit criteria:

- Rollback has been rehearsed.
- Release evidence is machine-readable.
- Main cannot be modified outside the approved path.

## Phase 4 — SAFe-inspired flow management

- Begin eight-week PIs and two-week system demos.
- Use WSJF for Epic and Feature ordering.
- Enforce capacity allocation and WIP limits.
- Run Inspect and Adapt and create measurable Improvement items.
- Track outcome status after release.

## Phase 5 — Optimization

- Calibrate risk rules from historical defects and appeals.
- Reuse immutable artifacts and evidence across tiers.
- Add dependency graph automation.
- Introduce risk-based test selection.
- Tune merge queue and concurrency settings from measured throughput.
- Compare AI and human contribution yield without using raw PR count as productivity.
