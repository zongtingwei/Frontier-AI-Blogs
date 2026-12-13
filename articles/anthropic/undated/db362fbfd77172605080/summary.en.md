---
article_id: db362fbfd77172605080
source_content_hash: cfaa1fa7d06cc9d35e766bd63ac2db17bad7ada76d51b68650e0054e300047dd
source_summary_hash: 9e81d3da18a9b4e00ccbb2110cd64d3db2ee38fe51d4b0c5dd65fc2c4e8e70bc
generated_at: '2026-12-13T12:42:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: produced durable code at roughly 4–10x the rate of non-users
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:34+00:00'
  input_hash: 2a64cf8656b70811255ce13ed3cc25b9a4f553015fe065fe18408d8ddcdf3dbc
---

# Deepgram ships 4–10x more durable code with Claude

Deepgram migrated its engineering to Claude: after comparative testing it chose Claude Code, then moved to Claude Enterprise in mid-2026 with centralized permissions and MCP whitelisting. Internal cohort analysis claims regular and heavy Claude users produce durable code at roughly 4–10x the rate of non-users, and customer incident triage went from days to minutes. Engineering uses CLAUDE.md, a SKILL.md skill library, and MCP connections to Slack, GitHub, Grafana, etc.; a multi-agent system, Deephive, supports customer support, the most productive team has about 95% of code written by Claude, and the research team replaced roughly 80% of its old research stack.

## Practical use

Shows concrete steps for agentic engineering transformation: tool selection via comparative testing, measuring code durability with internal cohort data, turning reusable solutions into company-wide skills, and human-review workflows in a multi-agent support system—useful for planning team-level AI tool adoption.

## Evidence and limitations

The figures are Deepgram self-reported or from its own internal analysis, not independent third-party evaluation. "Durable code" is a custom metric (share of code not later replaced), and the numbers should not be generalized to other teams or companies.

[Source](https://claude.com/customers/deepgram)
