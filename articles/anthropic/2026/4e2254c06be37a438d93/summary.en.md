---
article_id: 4e2254c06be37a438d93
source_content_hash: ab0787ec72f3552cebb0ef275f3774d26062122a9b196606f0a748ca7d9d56ea
source_summary_hash: 4beb36ba1496e131382c7fbb67bbbaf87a8ebfc2f17f27246964ec8304e9e6ee
generated_at: '2026-12-04T12:15:56+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Code's Write, Edit, and NotebookEdit tools can now refuse paths
  outside
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:57+00:00'
  input_hash: 7362d6dcabf960b6179da7c5aecc4f8f4e07c1796a76392d1b93f325b4bf34e0
---

# Claude Code Can Block Writes Outside Working Directories

The changelog said Claude Code's Write, Edit, and NotebookEdit tools could refuse paths outside working directories in every permission mode. Setting permissions.blockWritesOutsideWorkingDirectories kept those three tools inside the project, and a matching setting already existed for reads. The feature required Claude Code 2.1.314 or later, and organizations could deploy it through managed settings.

## Practical use

Project administrators could use the setting to tighten write boundaries for the three file-editing tools and deploy a consistent configuration through managed settings.

## Evidence and limitations

The restriction did not cover shell commands, MCP tools, or hooks. Sandboxing was needed to limit where shell commands wrote, so this option alone did not isolate every possible write path.

[Source](https://claude.com/changelog/claude-code-block-outside-edits)
