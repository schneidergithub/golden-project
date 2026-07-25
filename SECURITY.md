# Security Policy

Report vulnerabilities through private vulnerability reporting rather than public issues.

## CI/CD trust boundaries

- Pull request workflows from untrusted branches receive no secrets and read-only permissions.
- Metadata-only workflows must not check out or execute contributor code.
- Privileged deployment jobs consume immutable artifacts produced by earlier unprivileged jobs.
- Promotion credentials belong to a GitHub App with narrowly scoped permissions and no ruleset bypass.
- Workflow-file changes use a separate human-authorized promotion path; the standard promotion App intentionally lacks Workflows write permission.
- Workflow, action, CODEOWNERS, security, authentication, cryptography, infrastructure, and migration changes require human code-owner review.

## Prohibited contribution content

Do not commit:

- Private keys or certificates
- `.env` files containing values
- Access tokens or passwords
- Production database exports
- Proprietary datasets without authorization
- Security test payloads containing live credentials
