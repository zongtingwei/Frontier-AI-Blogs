# Scaling Managed Agents: Decoupling the Brain from the Hands

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-08

Anthropic describes Managed Agents, a managed service on the Claude Platform that decomposes agents into three independently replaceable interfaces: session (an event log), harness (the loop that calls Claude), and sandbox (the execution environment). The blog says a single-container coupled design made failures hard to debug and left credentials inside the container vulnerable to prompt injection; after decoupling, p50 TTFT dropped roughly 60% and p95 dropped over 90%, and MCP proxies and Git repo tokens let sandboxed code run without touching credentials.

## Practical use

Useful for understanding architecture for long-running agent systems: isolating volatile implementations behind stable interfaces, security patterns for moving credentials out of the sandbox, and context management that treats session logs as queryable objects outside the context window—all applicable to building your own agent infrastructure.

## Evidence and limitations

This is Anthropic's official design writeup of its own service; the performance figures (TTFT reductions) are self-reported without experimental detail. Interface capabilities and availability follow official documentation and may change with product updates.

[Source](https://www.anthropic.com/research/managed-agents)
