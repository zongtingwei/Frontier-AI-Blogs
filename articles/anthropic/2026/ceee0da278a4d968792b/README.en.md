# Anthropic outlines practical principles and safety design for trustworthy AI agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-09

Anthropic presents five principles for building AI agents: human control, alignment with user intent, safe interactions, transparency, and privacy. It describes four layers—model, harness, tools, and environment—and uses a Claude Cowork expense reimbursement example, Claude Code’s Plan Mode, and coordination among multiple subagents to illustrate how permission settings and plan approval implement human control. It discusses layered defenses against prompt injection, including model training to recognize attacks, production traffic monitoring, and external red-team testing, and recommends that standards bodies such as NIST establish shared benchmarks for injection resistance and communicating uncertainty.

## Practical use

The article helps product and security teams identify oversight points across agent system layers, including permission tiers, plan approval workflows, and when agents should pause to ask users, while outlining ecosystem governance approaches involving benchmarks, evidence sharing, and the MCP open standard.

## Evidence and limitations

The article draws on Anthropic’s experience designing its own products and its official reports; training results, such as Claude proactively seeking confirmation roughly twice as often on complex tasks, come from company-reported research. Anthropic acknowledges that current defenses cannot fully prevent prompt injection, and its ecosystem recommendations are proposals rather than validated standards.

[Source](https://www.anthropic.com/research/trustworthy-agents)
