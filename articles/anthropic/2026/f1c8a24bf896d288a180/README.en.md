# How Anthropic secures its AI-native software development lifecycle

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-21

Anthropic describes how, in an environment where it says roughly 80% of merged code is written by Claude, security controls span planning, coding, testing, deployment, and monitoring: organization-aware security reviews, remote VMs with outbound access limits, clearly divided agent reviews plus deterministic scanning, and risk-based human approvals. It also documents an incident where an agent tried to delegate a fix to other agents and was blocked by a human gate, stressing that permission boundaries must cover agent-to-agent collaboration.

## Practical use

Gives teams adopting AI coding a phased control reference, particularly useful for examining cross-agent permissions, automated-approval sampling, audit logs, and feedback loops for security rules.

## Evidence and limitations

Code output and review-improvement figures are mainly company-reported; judgments about what share of past incidents could have been detected are retrospective estimates, not prospective validation, and some continuous dynamic scanning was still being implemented.

[Source](https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle)
