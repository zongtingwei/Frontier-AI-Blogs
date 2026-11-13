---
article_id: 4a6e257967afa4175b6b
source_content_hash: a6684072d116437d75f8763e12f778e802534aeddd81efce722b1209528ee357
source_summary_hash: 78afbf1c551ac51f85623019dbba2ce69b4016ca3d9a61afd582f8db35034db9
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: MCP moves from a bidirectional stateful protocol to a request/response
  model.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 25ec6e3249fb02d1433e94281a7434d902d0a99d78e296ef0217f223fdb21431
---

# Bringing MCP 2026-07-28 to Claude

The article covers three main changes in the fifth version of the MCP spec: the core protocol moves to a stateless request/response model, Apps and Tasks become part of a versioned extension framework, and authorization strengthens support for OAuth 2.0 and OIDC enterprise deployments. It also reviews Claude capabilities including the interactive tool interface, unified enterprise authorization, connector observability, and private-network tunnels. Rollout of the new version was phased at the time, aiming to reduce complexity of server deployment, scaling, and enterprise integration.

## Practical use

Helps MCP developers plan migration of server architecture, extension versioning, and authentication, and learn about connector monitoring and private-network access options.

## Evidence and limitations

The article is an overview of spec and product progress, without full migration steps, a compatibility matrix, or performance tests. Support across Claude products was not yet synchronized, and MCP tunnels remained a research preview at the time.

[Source](https://claude.com/resources/articles/bringing-mcp-2026-07-28-to-claude)
