# Chromium User Namespaces in the Claude Code Linux Sandbox

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-20

The blog states that on Linux, setting `sandbox.allowNestedUserNamespaces` to `true` allows sandboxed commands to create user namespaces. This enables tools such as Chromium that require them, letting browser testing retain the sandbox configuration. The tradeoff is that code from a sandboxed command may end up running outside the sandbox, so none of its restrictions should be relied upon while the option is enabled; it should be turned on only where needed.

## Practical use

It provides a concrete Linux browser-testing setting and clearly identifies when the sandbox must not be treated as a security boundary.

## Evidence and limitations

The feature materially weakens the sandbox boundary; supported distributions, compatibility scope, and security test results are not provided.

[Source](https://claude.com/changelog/claude-code-sandbox-user-namespaces)
