# MCP's fifth spec release lets servers run on serverless and edge infrastructure

Source: https://claude.com/changelog/mcp-2026-07-28

The fifth spec release of the Model Context Protocol is now live:

- **Stateless core.** MCP moves from a bidirectional stateful protocol to a request/response model, so servers can deploy on serverless and edge infrastructure.
- **Standardized extensions.** MCP Apps and Tasks now ship under a versioned extensions framework, a formal path to add things like interactive UIs and long-running work without changing the core protocol.
- **Hardened authorization.** Authorization now aligns with production OAuth 2.0 and OIDC deployments, so servers connect to enterprise identity systems such as Entra or Okta without workarounds.

Support is rolling out across Claude products.
