# Automate security reviews with Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-06

The article describes the then-new Claude Code security review feature: developers can run /security-review in the terminal to check for potential vulnerabilities, or use GitHub Actions to automatically review new pull requests with fix suggestions. Checks cover injection, permissions, data handling, and dependency risks, with customizable false-positive filtering; Anthropic self-reported using it to find and fix a DNS-rebinding-related remote code execution vulnerability and an SSRF vulnerability.

## Practical use

Provides a concrete path for teams to embed security checks into pre-commit workflows and CI/CD, showing how customizable rules combine with automated fix assistance.

## Evidence and limitations

The effectiveness claims come from Anthropic's internal cases; detection rates, false-positive rates, and independent controlled evaluations are not provided, so full vulnerability coverage cannot be guaranteed.

[Source](https://claude.com/resources/articles/automate-security-reviews-with-claude-code)
