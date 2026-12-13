# Automate security reviews with Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-06

Claude Code adds two security review features: a /security-review terminal command that scans for SQL injection, XSS, auth flaws, insecure data handling, and dependency vulnerabilities before commits, with fix implementation; and a GitHub Action that automatically reviews changes on each new pull request, supports custom rules to filter false positives, and comments inline in the PR. Anthropic reports that the Action has found and fixed a DNS rebinding remote code execution vulnerability and an SSRF vulnerability in its internal code.

## Practical use

Developers can learn how to run ad-hoc security analysis before commits and integrate automated security reviews into CI/CD and PR workflows; configuration steps are in the official documentation.

## Evidence and limitations

Both features were available to all Claude Code users at publication; detection capability and false-positive rates rest on company-reported cases with no independent evaluation data.

[Source](https://claude.com/resources/articles/automate-security-reviews-with-claude-code)
