# Security policy

## Scope

DevPulse is a local repository hygiene tool. It is not a security scanner and its secret-pattern checks are incomplete heuristics.

## Reporting a vulnerability

Please do not publish exploitable details or real credentials in a public issue. Contact the repository maintainers privately using the security contact configured on the GitHub repository. Until a private contact is configured, open a minimal issue asking for a secure reporting channel without including sensitive details.

## User guidance

If a credential may have been committed, revoke or rotate it immediately, inspect repository history and access logs, and follow the provider's incident-response guidance. Removing a string from the latest commit does not invalidate a leaked credential.
