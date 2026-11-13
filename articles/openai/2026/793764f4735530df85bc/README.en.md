# Making private MCP servers reachable without making them public

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-26

Secure MCP Tunnel lets customers run an open-source client in their private environment that receives MCP requests from OpenAI products via outbound HTTPS long-polling and forwards them to approved local servers, with no public inbound exposure. The design supports streaming events, authentication, enterprise proxy and certificate configuration, and limits connections via explicit targets and access controls. The article also introduces Harpoon, extending the same mechanism to registered REST targets while constraining methods, response sizes, and timeouts.

## Practical use

Provides an architectural reference for connecting private tools to managed agents, highlighting outbound connections, client backpressure, target allowlists, and inspectable local state.

## Evidence and limitations

Not requiring public exposure does not mean data stays on-network: requests, responses, and events are still relayed through the OpenAI-hosted tunnel endpoint; private authorization servers must separately satisfy OAuth reachability requirements, and this is not a general-purpose network bridge.

[Source](https://developers.openai.com/blog/connect-private-mcp-servers-to-openai-products)
