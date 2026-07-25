# Human + AI GitHub Collaboration Blueprint

A GitHub-native operating model for high-volume human and AI contributions. It combines:

- SAFe-inspired portfolio and planning practices
- GitHub Projects for structured work management
- Progressive CI/CD quality gates
- Isolated change promotion across `intake`, `development`, `staging`, and `main`
- Human accountability before release

## Core model

```text
Portfolio:  Idea -> Epic -> Feature -> Story/Enabler -> Outcome
Delivery:   Backlog -> Ready -> In Progress -> Staged -> Released -> Measuring
Promotion:  PR -> intake -> development -> staging -> main
Feedback:   System Demo -> Metrics -> Inspect and Adapt -> Improvements
```

Planning status and technical promotion status are deliberately separate. A feature can be in implementation while one of its PRs is already in staging and another remains in intake.

## Repository contents

- `.github/project-schema.yml`: authoritative Project field and workflow design
- `.github/policies/`: promotion, risk, CI budget, and governance policies
- `.github/workflows/`: secure starter workflows for admission and tiered gates
- `.github/ISSUE_TEMPLATE/`: Epic, Feature, Story, and Improvement issue forms
- `scripts/ci/`: policy validation, risk scoring, WSJF calculation, and evidence generation
- `docs/`: operating model, governance, rollout, and runbooks

## Branches

Create these permanent branches:

```text
intake -> development -> staging -> main
```

Contributor branches should be ephemeral:

```text
ai/<agent>/<issue>-<slug>
human/<user>/<issue>-<slug>
fix/<issue>-<slug>
```

Require squash merging into `intake`. The promotion controller then carries one squash commit at a time to the next tier through an isolated promotion PR.

## Security model

1. Untrusted PR metadata is inspected without checking out contributor code.
2. Contributor code executes only in workflows with read-only permissions and no secrets.
3. Deployments use protected environments after prior gates pass.
4. A GitHub App performs promotion; it has no review or ruleset-bypass authority.
5. Changes to workflows, security controls, infrastructure, authorization, or cryptography require human CODEOWNER review.

## Initial setup

1. Create the four permanent branches.
2. Create an organization Project and implement `.github/project-schema.yml`. A local bootstrap utility is provided in `scripts/project/bootstrap_project.py`.
3. Configure repository variables listed in `.github/project-config.example.env`.
4. Install a promotion GitHub App with only Contents and Pull requests write permissions.
5. Configure rulesets from `.github/policies/ruleset-intent.yml`.
6. Start rulesets and promotion automation in observe-only mode.
7. Run:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/ci/validate_blueprint.py
python3 scripts/project/bootstrap_project.py --project-id PVT_xxx --dry-run
```

8. Replace the example `make` gate commands with repository-specific build and test commands.
9. Activate enforcement incrementally using `docs/implementation/rollout-plan.md`.

## Important limitation

`.github/project-schema.yml` and the policy YAML files are declarative source-of-truth documents for your automation. They are not native GitHub import formats. The workflow and bootstrap implementation should translate them into GitHub Projects fields, rulesets, labels, and checks through the GraphQL and REST APIs.
