---
article_id: 793764f4735530df85bc
source_content_hash: e71a7a14c8c7ecf880c2ec1365514199269bef01f35c03e06e0c2a382bc94513
source_summary_hash: 4c4f5c879f60663e996a0b9d1ccc3f2a59c490d302590e2774d01da8dd99a188
generated_at: '2026-11-13T10:47:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Requests, responses, and intermediate events are relayed through the
  OpenAI-hosted tunnel endpoint.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: e44deeb4e190a8083f6cdba99a20187fe2c2dac58acbe51dcafc477a2f2f5af4
---

# Making private MCP servers reachable without making them public

Secure MCP Tunnel lets customers run an open-source client in their private environment that receives MCP requests from OpenAI products via outbound HTTPS long-polling and forwards them to approved local servers, with no public inbound exposure. The design supports streaming events, authentication, enterprise proxy and certificate configuration, and limits connections via explicit targets and access controls. The article also introduces Harpoon, extending the same mechanism to registered REST targets while constraining methods, response sizes, and timeouts.

## Practical use

Provides an architectural reference for connecting private tools to managed agents, highlighting outbound connections, client backpressure, target allowlists, and inspectable local state.

## Evidence and limitations

Not requiring public exposure does not mean data stays on-network: requests, responses, and events are still relayed through the OpenAI-hosted tunnel endpoint; private authorization servers must separately satisfy OAuth reachability requirements, and this is not a general-purpose network bridge.

[Source](https://developers.openai.com/blog/connect-private-mcp-servers-to-openai-products)
