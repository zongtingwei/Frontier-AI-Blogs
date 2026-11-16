---
article_id: ceee0da278a4d968792b
source_content_hash: 28d0c1f033baf54128fb30bd894736bce35ba9131a6a7fba06444a11bf158bb3
source_summary_hash: c017cdd735d71fe92c2d81aee76d2b408036d5041d7bac9df08ba468d7f5db6b
generated_at: '2026-11-16T06:36:00+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: they can write and execute code, manage files, and complete tasks that
  span multiple applications
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:38:30+00:00'
  input_hash: d82e46046fbba35b830ab09d120cdc877b5b9d99e452c92e362cdf9fda546deb
---

# Anthropic outlines practical principles and safety design for trustworthy AI agents

Anthropic presents five principles for building AI agents: human control, alignment with user intent, safe interactions, transparency, and privacy. It describes four layers—model, harness, tools, and environment—and uses a Claude Cowork expense reimbursement example, Claude Code’s Plan Mode, and coordination among multiple subagents to illustrate how permission settings and plan approval implement human control. It discusses layered defenses against prompt injection, including model training to recognize attacks, production traffic monitoring, and external red-team testing, and recommends that standards bodies such as NIST establish shared benchmarks for injection resistance and communicating uncertainty.

## Practical use

The article helps product and security teams identify oversight points across agent system layers, including permission tiers, plan approval workflows, and when agents should pause to ask users, while outlining ecosystem governance approaches involving benchmarks, evidence sharing, and the MCP open standard.

## Evidence and limitations

The article draws on Anthropic’s experience designing its own products and its official reports; training results, such as Claude proactively seeking confirmation roughly twice as often on complex tasks, come from company-reported research. Anthropic acknowledges that current defenses cannot fully prevent prompt injection, and its ecosystem recommendations are proposals rather than validated standards.

[Source](https://www.anthropic.com/research/trustworthy-agents)
