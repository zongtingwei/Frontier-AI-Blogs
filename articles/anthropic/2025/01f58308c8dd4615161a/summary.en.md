---
article_id: 01f58308c8dd4615161a
source_content_hash: 23bb13e2d82e0e435dd5ef4eacf65c35dbe8383350c4543fb38f3ddf53b1e265
source_summary_hash: 7b128e6f10f4304d93b65788759c0ba9b0641f742b006e312c781edef4f986df
generated_at: '2026-12-13T12:41:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: is an open standard that defines how LLMs communicate with external
  systems
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:10+00:00'
  input_hash: e06735226d7cffb4cd96b45b40552645e57dc7c8e89ef2b3bc607cb839911e45
---

# What is Model Context Protocol? Connect AI to your world

This blog introduces Model Context Protocol (MCP), an open standard defining how LLMs communicate with external systems, likened to a universal interface like USB-C. MCP was designed by Anthropic's David Soria Parra and Justin Spahr-Summers, based on the Language Server Protocol, and open-sourced in November 2024. It uses a client-server bidirectional architecture where AI applications implement MCP Clients and applications/databases provide MCP Servers, eliminating the need for custom integrations per app; the post lists examples of Connectors in Claude such as Canva, Notion, Linear, Figma, Stripe, and Sentry.

## Practical use

Readers can quickly understand MCP's positioning, how it works, and who it suits; developers can learn how to build custom MCP Servers in TypeScript or Python, while general users can learn how to configure Connectors in Claude to link common tools.

## Evidence and limitations

This is an official Anthropic introduction page focused on concepts and ecosystem description, with no technical specification details or performance benchmarks. The listed Connectors and ecosystem descriptions reflect the state at publication time; actual available integrations should be checked against official documentation.

[Source](https://claude.com/resources/articles/what-is-model-context-protocol)
