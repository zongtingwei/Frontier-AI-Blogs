---
article_id: 76ad03faef3513544778
source_content_hash: a588e5de00d2f29a05a18b133490afc95edd411659e695c3c6005fa170620cab
source_summary_hash: 9bec0a7195d2dc09a09ea0e6a2f5abff562654df3d64fdb0707528d7c4b7a85b
generated_at: '2026-12-04T12:17:10+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: This covers Claude Code (local mode) and Cowork (local mode)
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:10+00:00'
  input_hash: 5c40e171eaaf1d6580ee261567fa4e89296148f3681c549a391b96a76650814c
---

# HIPAA Coverage for Local Claude Code and Claude Cowork

The blog states that, on HIPAA-ready Claude Enterprise plans, Claude Code and Cowork running in local mode on a member's own computer could be covered on request under Anthropic's business associate agreement (BAA) without zero data retention. Members could also use Covered Models such as Claude Fable 5 under the BAA. Cloud sessions, IDE extensions, beta features, connectors, MCP servers, plugins, and skills are not covered. Organizations with an Anthropic account team can request the configuration; after the account team makes it available, the Primary Owner applies it, and the organization-wide configuration cannot be removed by the Primary Owner.

## Practical use

Compliance teams can use this to delineate covered local deployments from excluded components and assess the request process and administrative impact of an irreversible organization-wide configuration.

## Evidence and limitations

Coverage is limited to qualifying Enterprise local modes and the conditions in the original article, and it requires a request rather than applying automatically. It cannot be extrapolated to cloud sessions or other extensions, and specific compliance obligations still require checking the underlying terms.

[Source](https://claude.com/changelog/hipaa-claude-code-cowork-local)
