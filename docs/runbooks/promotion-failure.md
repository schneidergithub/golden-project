# Promotion Failure Runbook

1. Identify the failed tier and exact required check.
2. Preserve logs, test reports, artifact digest, and evidence manifest.
3. Set Project fields:
   - `Promotion State = Failed`
   - `Failure Category = <category>`
   - `Blocked Reason = <reason>` when applicable
4. Do not repair the shared target branch directly.
5. Create a corrective commit against the original change or a new linked PR.
6. Rerun lower-tier checks when the correction changes executable behavior.
7. Create a new isolated promotion branch; do not overwrite failed evidence.
8. Escalate repeated or cross-change failures to the Flow Steward.
9. Open an Improvement item when the failure reveals a systemic control weakness.

## Appeal

An appeal must state:

- Failed rule or test
- Why the result is believed to be incorrect
- Reproduction evidence
- Requested disposition

The reviewer must be independent of the authoring agent or person. An accepted appeal applies only to the affected PR and does not bypass higher tiers.
