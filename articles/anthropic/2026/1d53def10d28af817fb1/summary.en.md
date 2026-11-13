---
article_id: 1d53def10d28af817fb1
source_content_hash: c60263302b835912398064abdf96041ae3dde8594cf5b3c591aed8f70730a3b7
source_summary_hash: a2a78a1a0be0d33a4a1429710abca819b8d098d242f396e2e7ae9b1a52cdcb8e
generated_at: '2026-11-13T10:44:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The new session endpoints return a consolidated, server-hosted transcript
  for each Cowork and Claude Code session
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: f61003216c5a63e84866008674d4ac8161da6c00cd2da5fd1a4fcd1ca91a2d1a
---

# Compliance API coverage extends to Claude Cowork and Claude Code

The article describes new session endpoints in the Compliance API that consolidate Cowork and Claude Code prompts, replies, tool activity, and metadata such as identity and timestamps into server-hosted records for enterprise audit and e-discovery. At publication the feature was in public beta, with an August 26 update noting full availability for Cowork desktop, web, and mobile and Claude Code CLI and desktop, while the Microsoft 365 plugin and Claude Science remained in testing. The new endpoints reuse existing access keys and can run alongside OpenTelemetry.

## Practical use

It helps enterprise compliance teams determine which session content, identity information, and product endpoints can be centrally exported, reducing the need to build separate logging systems for each interface.

## Evidence and limitations

The main text's beta scope explicitly excluded Claude Code on the web, Code used via Claude Platform, and Bedrock, Vertex AI, and Foundry sessions. The update banner does not explicitly modify these exclusions, so coverage across all channels cannot be inferred.

[Source](https://claude.com/resources/articles/compliance-api-cowork-and-claude-code)
