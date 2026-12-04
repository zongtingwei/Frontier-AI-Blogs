---
article_id: 31ed7a1049daaa3e5001
source_content_hash: c8ae38ce376241571ac98f0df0de49779b045910649ed6a757c74598b1ed7ee5
source_summary_hash: f17de37290d3e7b214adbc0c0f083b927bb4ed2c01f6eb41e78d6ea3ab69bf85
generated_at: '2026-12-04T12:16:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Some products aren't covered, including Claude Code on the web
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:04+00:00'
  input_hash: a4120e882d7dad7b7eeb7499a66ecc0bf2e6e48808cf51b1e353b0436b3743e0
---

# Claude Enterprise Project Tags Group Spend by Cost Code

The changelog says Claude Enterprise project tags could report spend against codes already used by finance teams, such as charge codes or client-matter numbers. An Owner created a tag in Organization settings, anyone who could edit a project set its value, and spend was grouped by tag under Usage > Spend by project. Tags covered chat and Cowork within a project, plus terminal or desktop Claude Code after adding the project ID to `settings.json` as `attributionProject`. The beta was already enabled for eligible organizations, but Claude Code on the web, Claude in Slack, Claude in Chrome, and the Claude API were not covered. Work outside a project and earlier spend were not tagged, so tags had to be set before work began.

## Practical use

Organizations could map Claude usage costs to existing financial or client-matter codes for project-level spend grouping and reconciliation, with an explicit attribution setting for Claude Code.

## Evidence and limitations

Web Claude Code, Slack, Chrome, and API usage were excluded, and historical or out-of-project spend could not be tagged. Some organizations were excluded, including those with HIPAA configurations, customer-managed keys, zero or minimal data retention, or data stored outside the US.

[Source](https://claude.com/changelog/project-tags)
