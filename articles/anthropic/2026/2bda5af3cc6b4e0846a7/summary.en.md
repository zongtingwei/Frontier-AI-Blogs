---
article_id: 2bda5af3cc6b4e0846a7
source_content_hash: aa53dfa5e124ea0af5af18c3bf7f3d02b72fdfb78f6d0ca35702f727140c2364
source_summary_hash: 11a13700cc5865faf18ef216eb058174430bc40ff6379afd70a21fc8f82399ba
generated_at: '2026-12-16T03:43:42+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: that entry now turns off Claude's memory outside Code too
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:43:42+00:00'
  input_hash: e2ec3404ce3e3c4cc6c7f6c173de1bd3896731d799f071796d72351b425a20e6
---

# New memory disable control for Claude Desktop on third-party

The blog stated that admins can add mcp__memory to disabledBuiltinTools to turn off Claude's memory outside Code. If this entry was already being used to block an MCP server named memory, it now also turns off that memory functionality.

## Practical use

This can be used to disable memory outside Code in managed desktop environments and to review existing tool-disable configurations so the entry's additional effect is not overlooked.

## Evidence and limitations

The entry works only in Claude Desktop on third-party (3P) version 19.9903.0 and later; the blog does not describe behavior for other clients or versions.

[Source](https://claude.com/changelog/desktop-turn-off-memory)
