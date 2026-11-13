---
article_id: 8b06cf47c8014bda20cb
source_content_hash: 9987b6271b2f2217cf59255273b8990cb9c96878ab31d90edd2d460f3a7d7a50
source_summary_hash: ca4b421c390f391b199433661f3d1c173ef6cbbdd87c4a6bd0f5083bbc348cd0
generated_at: '2026-11-13T10:47:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Compare tool calls across Claude, Claude Code, Cowork, and more to
  understand where users are engaging.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: c0849dc3150e179208928eba4d5e1f3249be0382f7617501b451f98e06dbe1be
---

# Observability for developers building connectors

The article describes the connector dashboard, then in public beta, which lets developers with connectors listed in the directory monitor active users, tool call volume, rankings, health scores, error rates, and latency, and compare usage across Claude products. Access requires Team or Enterprise admin or owner permissions, with Enterprise able to authorize via custom roles; developers can also submit MCP servers directly within Claude to join the directory.

## Practical use

Helps connector maintainers combine adoption data, per-tool errors, and cross-product usage to locate failures and prioritize improvements.

## Evidence and limitations

Scope is limited to published connectors on specific plans and permissions. The article does not explain how metrics are computed, data retention, or any measured effectiveness of the dashboard for fault diagnosis.

[Source](https://claude.com/resources/articles/observability-for-developers-building-connectors)
