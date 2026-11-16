# How we built Claude Code auto mode: a safer way to skip permissions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

Anthropic's blog describes Claude Code's new auto mode, a middle ground between the default sandbox and --dangerously-skip-permissions that delegates approvals to model-based classifiers. The system has two layers: server-side prompt-injection probes scanning tool outputs, and a transcript classifier (running on Sonnet 4.6) that uses a single-token fast filter, with chain-of-thought re-review only for flagged high-risk actions like out-of-project shell commands and network requests. By design the classifier excludes assistant messages and tool outputs, seeing only user messages and tool calls; evaluation showed the deployed pipeline's end-to-end false positive rate dropped from 8.5% to 0.4%, with a 17% false negative rate on real over-aggressive actions (n=52).

## Practical use

It explains the threat model, layered classifier architecture, and design tradeoffs of agentic permission systems—such as excluding assistant text to prevent injection, two-stage review to cut false positives and enable cache reuse, sub-agent handoff checks, and escalation to humans after 3 consecutive refusals—useful for building auto-approval or agent safety mechanisms.

## Evidence and limitations

The data comes from Anthropic internal real traffic (n=10,000) and a small labeled set (n=52, acknowledged by the authors as small), and the 17% false negative rate means dangerous actions can still slip through. The authors explicitly state auto mode is not suitable as a replacement for careful human review in high-risk infrastructure scenarios, and classifier judgment of authorization blast radius remains the main failure mode.

[Source](https://www.anthropic.com/research/claude-code-auto-mode)
