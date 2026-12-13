---
article_id: f67cb7a1fa4d9a80f65c
source_content_hash: ddcef71f3c281df3e7764520c6885508f5de3f92ed508aa3b2b8b11f12ae4780
source_summary_hash: 6fd5e94b156fff800d5fd990d2996a042a04ee226bb494198dbc5c6d2da03ff6
generated_at: '2026-12-13T12:40:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: every inference request routes through a signed WebSocket connection
  to a security server
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:51+00:00'
  input_hash: d7c7667c5d69535e5fbc2fdd42004e92aa91456d5e6ed00dc3a27a8b6481053b
---

# Inference hooks: inline data loss prevention for Claude Enterprise

Claude Enterprise has launched a beta feature called inference hooks, letting an organization's compliance teams inspect prompts and tool call responses before they reach Claude, with a self-hosted DLP server returning an allow or block decision that Claude enforces in real time. Each inference request routes through a signed WebSocket connection to a security server, covering chat, Claude Code, Claude Cowork and other surfaces, including tool call responses from MCP connectors, skills and plugins. The webhook-based protocol has a public schema, supports existing DLP platforms such as Netskope, Palo Alto Networks, Proofpoint and Zscaler, and offers shadow mode, role-based exclusions and percentage-based gradual rollout.

## Practical use

Enterprise security and compliance teams can learn how to configure a single enforcement layer that extends existing DLP programs across Claude's product surfaces and intercepts sensitive data before it reaches the model; security vendors can build integrations against the public schema.

## Evidence and limitations

The feature is in beta for Claude Enterprise customers, and the quoted comment from Bandwidth's VP of Security is a vendor-customer self-report; actual blocking effectiveness, performance overhead and configuration details need to be confirmed in official documentation.

[Source](https://claude.com/resources/articles/claude-enterprise-inference-hooks)
