---
article_id: 5d932221e114f9f0878e
source_content_hash: 129b60405e8486d98f77b75a84723bb73a93c005472b3a8b7a947f74cfa42cd0
source_summary_hash: 06f4147dd6d5d420594257267a2cd5db5d480fea783caec3c539ea6d46f1fcd9
generated_at: '2026-12-17T05:36:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Sending files and saving files are each off by default
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:43+00:00'
  input_hash: e9d5524124f5c28e54a1d16921b07c04d1e5959d655a5d3520d64e0a79e602c0
---

# File Transfers with Managed MCP Servers

The blog announced that Claude Desktop could send session files to http servers in third-party managedMcpServers and save files returned by those servers, except in SSH and WSL sessions. Sending and saving were each off by default and were enabled respectively by mcpFileUploadsEnabled and mcpFileDownloadsEnabled, with each setting applying to all such servers at once; Desktop version 19.28495.1 or later was required.

## Practical use

Administrators can use these settings to configure file exchange between the desktop client and managed MCP servers while reviewing the full server trust scope before enablement.

## Evidence and limitations

Each switch covers every relevant server, so it is appropriate only when administrators trust all of them; SSH and WSL sessions and older versions are excluded.

[Source](https://claude.com/changelog/desktop-3p-mcp-file-transfers)
