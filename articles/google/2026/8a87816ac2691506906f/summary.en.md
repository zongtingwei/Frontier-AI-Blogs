---
article_id: 8a87816ac2691506906f
source_content_hash: 4f4dedf1da2244ce6b4c8c0c09088742855b4ed9c78fefe1f89ef435d3d7a818
source_summary_hash: 262d01051c53c9ee1eb9dc17ae1f8e80efd7b75a45b555c53b8dd6d02482d710
generated_at: '2026-11-16T11:08:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: this update also introduces API support for suggested edits, allowing
  automated
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:56+00:00'
  input_hash: f895d6c3391f4e496d87094de0ab8a45a09084a266e5932f9bbe1c1c5a37b794
---

# Programmatic Comment and Suggestion Support in the Google Docs, Sheets, and Slides APIs

Developers can now programmatically create, read, and manage comments across Google Docs, Sheets, and Slides via their respective developer APIs. The Docs API also adds support for suggested edits, letting automated tools propose document revisions for user review rather than altering content directly. Programmatic comment support in the Docs, Sheets, and Slides MCP servers remains in developer preview.

## Practical use

Organizations can connect internal review tools, automated content pipelines, and project tracking systems directly to Workspace editors: the Docs API supports adding and replying to comments and submitting suggestions, the Sheets API supports cell-level comments, and the Slides API supports comments on individual slides and specific presentation elements.

## Evidence and limitations

Comment and suggestion operations are limited to the APIs' capabilities; MCP server support remains in developer preview. There is no admin control for the feature itself, though admins can control which apps access Workspace data.

[Source](https://workspaceupdates.googleblog.com/2026/09/programmatic-comment-and-suggestion.html)
