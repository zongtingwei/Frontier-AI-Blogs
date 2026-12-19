# Claude Can See Images Returned Through the MCP Connector

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

The changelog says that when a tool on a remote MCP server returns an image, the MCP connector now passes that image to Claude; previously, Claude received only text stating that the tool had returned an image. The feature was in beta for developers connecting directly to remote MCP servers from the Messages API. To enable it, developers had to send mcp-client-2026-11-21 as their only MCP beta header.

## Practical use

It tells Messages API developers using remote MCP servers how tool-returned images can reach Claude and which beta header enables the behavior.

## Evidence and limitations

The announcement covers only this direct connection method and describes a beta. It does not specify support in other clients, image formats, size limits, or recognition quality.

[Source](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)
