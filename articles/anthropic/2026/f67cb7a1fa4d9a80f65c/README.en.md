# Inference hooks: inline data loss prevention for Claude Enterprise

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-05

Claude Enterprise has launched a beta feature called inference hooks, letting an organization's compliance teams inspect prompts and tool call responses before they reach Claude, with a self-hosted DLP server returning an allow or block decision that Claude enforces in real time. Each inference request routes through a signed WebSocket connection to a security server, covering chat, Claude Code, Claude Cowork and other surfaces, including tool call responses from MCP connectors, skills and plugins. The webhook-based protocol has a public schema, supports existing DLP platforms such as Netskope, Palo Alto Networks, Proofpoint and Zscaler, and offers shadow mode, role-based exclusions and percentage-based gradual rollout.

## Practical use

Enterprise security and compliance teams can learn how to configure a single enforcement layer that extends existing DLP programs across Claude's product surfaces and intercepts sensitive data before it reaches the model; security vendors can build integrations against the public schema.

## Evidence and limitations

The feature is in beta for Claude Enterprise customers, and the quoted comment from Bandwidth's VP of Security is a vendor-customer self-report; actual blocking effectiveness, performance overhead and configuration details need to be confirmed in official documentation.

[Source](https://claude.com/resources/articles/claude-enterprise-inference-hooks)
