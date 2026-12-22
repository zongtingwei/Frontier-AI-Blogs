# Rethinking Claude Code best practices

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-16

The blog argues that Claude Code best practices have shifted from prompting to environment setup, covering onboarding, approvals, checks, and orchestration for long-running sessions. It explains cleaning outdated CLAUDE.md instructions with /doctor prompt-audit, configuring autoMode settings and deny rules, isolating risk via sandboxing or cloud sessions, having Claude self-verify with acceptance tests, Stop hooks, and scripts/check.sh, gating merges with CI, CODEOWNERS, and Claude Code Review, and using Projects main sessions to orchestrate multiple threads.

## Practical use

Readers can follow step-by-step instructions to audit and clean CLAUDE.md, tighten permissions and sandboxing, set up Stop hooks and CI checks, enabling safer unattended long-running Claude Code sessions that produce code passing checks. The post ends with a complete configuration prompt that can be pasted directly into a session.

## Evidence and limitations

All reported figures are company-reported: in an experiment with 1,053 paid testers, only about 14% detected dangerous commands, and auto mode blocked 89%; that test only measured detecting a single planted command, not real-world blocking rates in everyday sessions. The sandbox is not a security boundary and malicious code may still bypass it, Bash rules match only command text, cloud threads do not load repo deny rules and hooks, and some features (Projects, PR Steward, Claude Approvals, scheduled tasks) are beta or research preview, so settings should be checked against current documentation.

[Source](https://claude.dev/blog/rethinking-claude-code-best-practices)
