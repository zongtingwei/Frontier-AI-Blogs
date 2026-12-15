---
article_id: 253cb125cc36537cdb94
source_content_hash: 15a2e5789d60d279b64c8817caa6bf04854522d549e12b0e4f63cafed33d3e68
source_summary_hash: 03e06fd6602bdad6b5c6fdd62b0b329169d3fbc09bd629b03554da7d7ea9c3fd
generated_at: '2026-12-15T03:54:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When we asked 15 of our forward deployed engineers about their recent
  deployments, 14 said
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:32+00:00'
  input_hash: 27eb80e3af1630b8f2925465e144f2028ba269e1afdd104e316851b855f55b89
---

# Don't let infrastructure slow down your agent build

Anthropic's forward deployed engineers say enterprise agent project delays mostly stem from data, access permissions, and infrastructure rather than the agents themselves: 14 of 15 engineers surveyed said the infrastructure they needed wasn't ready at kickoff, with one project spending roughly five months just on data access. Using a manufacturing accounts payable invoice exception-handling agent as an example, the article lists the components required for production readiness: backend access and capacity, test case schemas and data ingestion, an MCP gateway, agent runtime, observability platform, evaluation harness, and release CI/CD pipeline. It details the consequences of missing each component, a first-week request checklist, responsibility assignments, and cases such as prototyping where the full infrastructure stack can be skipped.

## Practical use

Useful for planning first-week infrastructure requests, cross-team responsibility division, and evaluation setup for enterprise agent projects, so gaps don't surface only at first evaluation. The tables and self-check questions can serve directly as a project kickoff checklist.

## Evidence and limitations

Based on Anthropic's deployment team experience and self-reported survey data from 15 engineers; it is practical advice rather than systematic empirical research. It does not cover security and compliance details, and implementation varies by organization.

[Source](https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build)
