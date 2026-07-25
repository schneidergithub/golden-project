# Roles and Decision Rights

| Role | May do | May not do |
|---|---|---|
| AI Contributor | Open branches, issues, draft PRs, tests, and proposed fixes | Approve main, accept risk, alter rulesets, access production secrets |
| Human Sponsor | Confirm work is wanted, bound scope, answer product questions | Bypass technical evidence without documented exception |
| Intake Reviewer Agent | Classify, summarize, recommend, detect duplicates | Merge or adjudicate its own appeal |
| Promotion Controller | Create isolated promotion branches and PRs | Approve, bypass rules, modify policy, access production secrets |
| Unofficial Contributor | Review appeals, tests, instructions, and medium-risk changes | Final production risk acceptance unless separately authorized |
| Code Owner | Approve component and sensitive-path changes | Override unrelated controls |
| Official Maintainer | Final technical and release decision | Self-approve where separation of duties is required |
| Flow Steward | Manage WIP, dependencies, queues, metrics, demos, and improvement | Become a universal PR approval bottleneck |
| Product/Epic Owner | Own benefit hypothesis, priority, and outcome | Treat CI passage as proof of business value |

## Separation of duties

- The author may not be the only final reviewer for high-risk changes.
- AI-generated reviews are advisory and never satisfy final human approval.
- The promotion controller must not have ruleset bypass permission.
- Production environment approval should be separate from code authorship for critical changes.
