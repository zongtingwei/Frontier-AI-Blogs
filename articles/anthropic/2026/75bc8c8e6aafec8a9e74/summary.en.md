---
article_id: 75bc8c8e6aafec8a9e74
source_content_hash: 04db3cb29eea28adf9cbbfcc9058935cc117e28f969aee566c0fdae806db7390
source_summary_hash: fbce1c0f3b77b151d47dce65b7cd7f85ca9721b4a79c96d513d81b770838a525
generated_at: '2026-12-04T12:17:06+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: MCP moves from a bidirectional stateful protocol to a request/response
  model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:06+00:00'
  input_hash: bb2d0bde6418cd260d72ea8e63f869076ac22f916a3a17c5aa27aa534721bf73
---

# MCP's fifth specification adds stateless deployment and standardized extensions

The fifth Model Context Protocol specification changes MCP from a bidirectional stateful protocol to a request/response model, allowing servers to deploy on serverless and edge infrastructure. MCP Apps and Tasks now use a versioned extensions framework for additions such as interactive interfaces and long-running work without changing the core protocol, while authorization aligns with production OAuth 2.0 and OIDC deployments for enterprise identity systems such as Entra and Okta.

## Practical use

It provides a defined protocol direction for stateless MCP server deployment, governed feature extensions, and enterprise identity integration.

## Evidence and limitations

The changelog only says support was rolling out across Claude products. It gives no product completion schedule, migration compatibility guidance, or performance validation.

[Source](https://claude.com/changelog/mcp-2026-07-28)
