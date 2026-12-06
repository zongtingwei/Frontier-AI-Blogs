---
article_id: e83d3bf14c332da02d7f
source_content_hash: 44305f73747d30098cd578d7c476449f83f38e710e6f3b21d991c74d2e8771fb
source_summary_hash: 209d6e29e1fa80daea26b68d4eb559c1a5c5fa60f564c961083d9b356a8e6f47
generated_at: '2026-12-06T00:41:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: so an app can keep quick, local tasks on the device and hand off
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-06T00:47:59+00:00'
  input_hash: 8991d209d2b5ee1902fef83545718e927be8453d45fa99d01adb90ce8e94ce31
---

# Call Claude from Apple's Foundation Models framework

The blog introduces a new Swift package that integrates Claude with Apple's Foundation Models framework, letting apps call server-side Claude through the same LanguageModelSession API used for Apple's on-device model. Apps can keep quick, local tasks on the device and send requests requiring multistep reasoning, code generation, web search, or code execution to Claude; the package was in beta at the time.

## Practical use

It provides an integration reference for Swift apps that allocate tasks between on-device and server-side models through a unified session API.

## Evidence and limitations

The source lists iOS 27, iPadOS 27, macOS 27, visionOS 27, and watchOS 27 as supported systems, but provides no integration examples, performance benchmarks, or stability data. It therefore does not establish current availability.

[Source](https://claude.com/changelog/claude-in-apple-foundation-models)
