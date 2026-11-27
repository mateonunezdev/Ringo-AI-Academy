# Security policy

## Supported status

Version 1.0.0 is a local, single-user MVP bound to loopback. It is not approved
for public multi-user deployment.

## Reporting

Do not publish sensitive details in a public issue. Use the private security
reporting mechanism of the eventual GitHub repository once it is enabled. Until
then, contact the repository owner privately.

## Guarantees and limits

- Student code is not executed.
- Request bodies are validated and SQL values are parameterized.
- No credential is required for the built-in tutor.
- Runtime data is local and ignored by Git, but it is not encrypted at rest.
- CORS is not authentication. Public exposure requires identity, authorization,
  rate limiting, TLS, secure deployment headers, privacy review, and a new scan.

Run `npm audit` and `pip-audit` before every release.
