# How Anthropic Secures Its AI-Native Software Development Lifecycle

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-21

Anthropic Deputy CISO Jason Clinton describes how its security engineering team restructured security processes now that AI writes about 80% of merged code and engineer output per quarter is 8x higher than the 2021-2025 average. The article covers six stages: planning uses a Claude PSR app connected to an internal knowledge index for security reviews; coding reduces blast radius via CLAUDE.md, /security-review, and VMs with egress allowlists; CI uses multiple narrow-scope review agents alongside SAST tools, raising the share of substantive PR review comments from 16% to 54%, with an estimate that roughly one-third of historical claude.ai incident bugs could be caught by existing automation; monitoring uses alerting agents with single-purpose permissions that write post-incident reports but cannot auto-deploy fixes; governance applies risk tiering, shadow mode, sampled audits, and routes all agent actions to a SIEM.

## Practical use

Gives security teams and CISOs a referenceable checklist of AI-native SDLC controls and four transferable principles (ground agents in organizational context, least agency with hard boundaries, multi-agent gated review, single-purpose agent identities), useful for designing agentic code review, agent permission isolation, and governance auditing.

## Evidence and limitations

The content is Anthropic's self-reported internal practices and efficiency figures (e.g., the review comment increase and 1/3 bug-catch estimate are company estimates), not independently audited. Cited OSS vulnerability findings and customer cases (Intercom, CircleCI) are also self-reported; some processes depend on specific products like Claude Code and Claude Tag, and the article stresses processes must be continually revisited as model capabilities evolve.

[Source](https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle)
