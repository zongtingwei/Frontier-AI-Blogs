---
article_id: 8ea281e59384e48dc265
source_content_hash: 8c4a9a76246db8ba393da404e2312d034e6505466e183d41ee06b3c99f92ac80
source_summary_hash: 7c0d8796612b1ce41a88767fcdd797d3aa5f053452b8f92380233233fc699117
generated_at: '2026-12-17T05:36:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: MCP tunnels are now generally available on Claude Enterprise, so you
  can connect
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:43+00:00'
  input_hash: e7a16140d17bd32cbdade6f2cbfb34e6cc97275299fb4b30aa59986ef39b2493
---

# MCP Tunnels Become Generally Available on Claude Enterprise

MCP tunnels became generally available on Claude Enterprise, allowing Claude to connect to MCP servers inside a private network without opening inbound firewall ports; access required contacting an Anthropic account team. The infrastructure team runs the tunnel software inside the network, and members then use those servers as custom connectors.

## Practical use

Enterprises can connect internal tools and data services to Claude without adding inbound ports, with deployment handled by their infrastructure teams.

## Evidence and limitations

Tunnels are unavailable to HIPAA-ready organizations. Research-preview tunnels continue working but do not migrate automatically, and general-availability access requires contacting the account team.

[Source](https://claude.com/changelog/mcp-tunnels-is-generally-available)
