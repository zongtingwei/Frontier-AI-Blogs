---
article_id: 2e22760a99b9b288b63c
source_content_hash: d7cebb2b7eb7b4b30e3e7bd26c9bd0bf4622bf265e948d896952a71be0e72257
source_summary_hash: 93f24344fc41b69ef9595be12c443324b160ef7f43f83798ee1f236901a9bfc2
generated_at: '2026-12-13T12:41:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a sandbox you control and connect to your private Model Context Protocol
  (MCP) servers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:52+00:00'
  input_hash: fe39768643ff3ed4bac6c0644a6d2db28256607033529b78f13d747b859da503
---

# New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels

The blog describes two updates to Claude Managed Agents: self-hosted sandboxes let agents execute tools on your own infrastructure or hosted providers such as Cloudflare, Daytona, Modal, and Vercel, while the agent loop remains on Anthropic's infrastructure. MCP tunnels use a single outbound connection through a lightweight deployed gateway so agents can reach MCP servers on private networks without exposing public endpoints. Self-hosted sandboxes are in public beta and MCP tunnels are a research preview requiring access requests.

## Practical use

Enterprise users can learn how to run Managed Agents tool execution and private-network service connections within their own security perimeter, choose an appropriate sandbox provider, and deploy using the documentation and cookbooks.

## Evidence and limitations

At launch, self-hosted sandboxes are in public beta and MCP tunnels are in research preview; customer examples such as Amplitude, Clay, and Rogo are company-reported experiences, and feature availability may change in later releases.

[Source](https://claude.com/resources/articles/claude-managed-agents-updates)
