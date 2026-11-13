---
article_id: bded8ab9ae7c95b440d5
source_content_hash: ec2e802e01d37f61a66a5bb209cce7f7707406a6af1739db5fc105df9a2b56e7
source_summary_hash: 821e26b84c87613cc94d3fe53eba05cc4e7ee0da8aa692b32c0d6fd25231cfb7
generated_at: '2026-11-13T10:41:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A mod can rewrite a prompt, add new UI, replace a built-in feature
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: 7865eb7866ae9538927ccfd41990cd02c6bf89efaa33b93989799602a1a4403e
---

# Customize Claude Code with mods

The article introduces mods, then newly available in Claude Code: TypeScript functions shipped with plugins that can modify prompts, tool calls, permission requests, and the interface, in both the CLI and desktop app. Mods can run before or after events, replace or wrap them, compose by load order, and replace modularized built-in features. Teams can use them to add confirmations for production operations, auditing, and pipeline status displays, while managed environments limit some high-risk overrides through priority-loaded security modules.

## Practical use

Helps developers work out how to implement customization needs beyond hooks, and gives enterprises a reference for designing plugin load order, auditing, and permission controls.

## Evidence and limitations

Mods do not run in a sandbox and hold the same machine access as Claude Code. The specific restrictions of sec-default cannot be equated with comprehensive isolation of arbitrary plugin code.

[Source](https://claude.com/resources/articles/claude-code-mods)
