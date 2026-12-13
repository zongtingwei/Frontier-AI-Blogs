---
article_id: 3690547d3dfd3d80e37f
source_content_hash: 3687768d42999a4089eb934d40b6322675c882401f6a779293489b297d67846a
source_summary_hash: e1e9662698f40e86cb033e5becb8fd819cb673a70c3e301848ef184501aeb25d
generated_at: '2026-12-13T12:43:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Ability to efficiently process over 1 million RCAs (Root Cause Analysis)
  a year
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:42+00:00'
  input_hash: ead6d7cfa180dc6efa011616cf45fff41698cf615d654aacda32762a1a0d2bf1
---

# How Sentry built end-to-end bug fixing with Claude Managed Agents

This blog describes how Sentry extended its debugging agent Seer using Claude Managed Agents: Seer uses Claude to analyze telemetry for root cause analysis (RCA), then hands off to a Claude agent running on Managed Agents to plan a fix, modify code, and submit a PR. Anthropic reports it processes over 1 million RCAs per year and provides near-instant review for over 600,000 PRs monthly; one engineer completed the initial integration within weeks, avoiding the operational burden of building their own agent runtime and sandbox. For security, Sentry calls Claude through Vertex AI to meet data residency requirements.

## Practical use

Shows how an enterprise used a managed agent runtime to extend automated bug diagnosis all the way to mergeable pull requests, and how Vertex AI was used for data residency, as a reference for building similar debugging-to-fix workflows.

## Evidence and limitations

This is an Anthropic-published customer case; the figures (1M RCAs/year, 600K PRs/month, weeks to launch) come from Sentry's own reporting or official statements without independent verification. The post does not provide quality metrics such as PR merge rates or code correctness.

[Source](https://claude.com/customers/sentry)
