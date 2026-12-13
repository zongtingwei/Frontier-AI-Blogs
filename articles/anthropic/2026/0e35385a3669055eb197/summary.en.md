---
article_id: 0e35385a3669055eb197
source_content_hash: a7ef440edf23202a310c929a944049442d6f2c11797e691d8c5a88cdef54393c
source_summary_hash: ff7f2995335ecd6d047f0f8eb360f928e0af129679aa0af0ad93ca5f99f22c22
generated_at: '2026-12-13T12:40:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each submission is checked and safety-scanned as soon as you submit,
  so you catch issues early.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:47+00:00'
  input_hash: 69403676753c8465e505a2c2d90e0bac003f56d1a04f2d4804ab7be3b6009b1b
---

# Build Plugins for Claude

The blog describes Claude plugins as the main form of third-party extension, able to package MCP connectors, Agent Skills, or both. Developers can submit a single MCP connector or a plugin package (hosted on GitHub; in Claude Code packages may also include LSPs, commands, hooks, and agents) via a new directory submission portal, with automatic validation and safety scanning at submission, review status tracking, and suggested edits. After launch, plugin owners get install data broken down by product surface and version, plus listing browse and search source analytics; the post also covers MCP 2.0 stateless core and two extensions, MCP Apps and Enterprise Managed Auth.

## Practical use

Helps developers understand the two submission paths, the review and release process, and the post-launch usage and discovery analytics available, so they can use the data to prioritize fixes and new features. It also notes that MCP 2.0 and its extensions can improve in-chat interaction UIs and enterprise OAuth experiences.

## Evidence and limitations

The submission portal is limited to developers on paid Claude plans. As a product announcement, it gives no specific review timelines or approval rates, and some features (such as a unified discovery experience and broader MCP support) are announced future plans whose actual availability depends on official documentation.

[Source](https://claude.com/resources/articles/build-plugins-for-claude)
