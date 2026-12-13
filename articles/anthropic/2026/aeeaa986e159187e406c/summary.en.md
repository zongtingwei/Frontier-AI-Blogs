---
article_id: aeeaa986e159187e406c
source_content_hash: 6bd7c8b0c2edbd8d373d1c16b49b62a9f924d3cd3567ab9aa821b8e7ed56cd5c
source_summary_hash: bbaf23a036fdd0e82adcb5d59d3b479ea189dfa7cd6746c3c760414d543807a3
generated_at: '2026-12-13T12:40:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 50+ agents built with Managed Agents in production
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:57+00:00'
  input_hash: f9aeee000bc5856c89066f3151db2a6fd4b6e664ad1818611d1682aaa94c6745
---

# How ABC Legal turned every employee into a builder with Claude Managed Agents

ABC Legal, a US legal document service company, rolled out Claude Enterprise to its roughly 1,100 employees under CTO Brandon Fuller and then adopted Claude Managed Agents, defining agents as configuration and prompt code in git repos deployed, reviewed, and rolled back via pull requests. The company trained 15 non-developer steering committee members with Claude Code, and all built working agents within a week, with about 50+ agents live within a month. As of July 2026, the company reports 50+ agents in production covering service of process, eFiling rejection diagnostics, attorney scheduling, and financial AR reconciliation, with related manual task costs cut by roughly 50% and about 310 employees using Claude daily.

## Practical use

Demonstrates an enterprise approach to managing an agent fleet: everything as code, PRs as the control plane, human review before automation, harvester-tuner feedback loops, and measuring each agent by value-to-cost ratio—directly applicable to non-developer teams building production automation.

## Evidence and limitations

The efficiency and cost figures are company-reported by ABC Legal and not independently audited; results depend on its business structure and early deployment experience. Claude Managed Agents was still in an early stage at the time, and features and pricing may change as the platform evolves.

[Source](https://claude.com/resources/articles/how-abc-legal-turned-every-employee-into-a-builder-with-claude-managed-agents)
