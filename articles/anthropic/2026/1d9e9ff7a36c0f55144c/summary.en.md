---
article_id: 1d9e9ff7a36c0f55144c
source_content_hash: 4b1abf28c6cd0a88190b8b0c727cbc28067653da08f7d9dcd038cfe40ebfd964
source_summary_hash: 4596e8154e57b992706499e626d717ec7a703d43fc5a37061d7ddfc6c132f343
generated_at: '2026-12-10T07:40:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: your application can tell Claude that a result is coming later, so
  Claude can move on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:41:44+00:00'
  input_hash: 708a105fae6a7c0f27b3d6467d9ace3036f41b07228870c7eaa58628bc687bd9
---

# Keep agents working while they wait for tools

Anthropic has released async tools in the Messages API (GA) and in Claude Managed Agents (public beta). When enabled, an application can tell Claude that a tool result will arrive later, so Claude can continue other work instead of waiting—for example, writing release notes while a 20-minute test suite runs, then analyzing failures once tests finish. Existing tool definitions can be kept, and whether a result is deferred is decided per call.

## Practical use

Developers can learn the use cases for async tools (running tests, analyzing large datasets, searching across many documents) and the enabling conditions: Claude Opus 4.8 and newer models, supported via Messages API and Claude Managed Agents on Claude Platform, Claude Platform on AWS, and Anthropic-hosted Claude Models on Google Cloud; Bedrock, Google-hosted, and Microsoft Foundry support only the Messages API.

## Evidence and limitations

This is a product announcement with only official descriptions—no performance data or real-world run results. Async tools only provide a benefit when Claude has other parallelizable work, and availability depends on model version and platform support.

[Source](https://claude.com/resources/articles/async-tools)
