---
article_id: e2fa4eb774320f43c4ca
source_content_hash: 804c6145a4f1a7ea18cca0525f12fb5989ee122fd8c4b36634ee8bec6bebdee8
source_summary_hash: 9d457e14d4378cc9ebb030b992168c08bc750be17d8c51e8b3dacdd4f1417630
generated_at: '2026-12-19T06:29:38+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: When a tool on a remote Model Context Protocol (MCP) server returns
  an image in its result
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:38+00:00'
  input_hash: 5885eaf052e001d0d8ee04b0b2d2e977df718ef6275101c0df8a698f170fd457
---

# Claude Can See Images Returned Through the MCP Connector

The changelog says that when a tool on a remote MCP server returns an image, the MCP connector now passes that image to Claude; previously, Claude received only text stating that the tool had returned an image. The feature was in beta for developers connecting directly to remote MCP servers from the Messages API. To enable it, developers had to send mcp-client-2026-11-21 as their only MCP beta header.

## Practical use

It tells Messages API developers using remote MCP servers how tool-returned images can reach Claude and which beta header enables the behavior.

## Evidence and limitations

The announcement covers only this direct connection method and describes a beta. It does not specify support in other clients, image formats, size limits, or recognition quality.

[Source](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)
