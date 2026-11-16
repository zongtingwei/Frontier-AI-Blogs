---
article_id: 16f9544453cd2bcae7c7
source_content_hash: 615fe88b5a38e57d3bad9e174f8bb329e69851c7e572777ae106e00348cd0e0c
source_summary_hash: cdc09938df9a103a934dd6a4291fe87ff22542e83ea76e64b5a4f31f0b1d4de0
generated_at: '2026-11-16T11:26:58+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the on-device Apple model and cloud-hosted Gemini models sit behind
  a shared API surface
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:00+00:00'
  input_hash: b3146e533b691bbc2d2bdf3dc7bd5925517e4703720ae96f2d81d4fc4c3842ba
---

# Bringing Gemini to Apple Developers Through Foundation Models and Xcode

Updated on June 9, 2026, the blog described Gemini integration with Apple’s Foundation Models framework through the Firebase Apple SDK, then available as a preview. The listed operating systems started with iOS, macOS, iPadOS, visionOS and watchOS 27, with a shared API enabling switching between local and cloud models. It also described Firebase AI Logic as eliminating the need to maintain a separate backend, App Check as protecting against abuse, and Gemini configuration in Xcode for code review, fixes and feature development, with separate authentication options for individuals and enterprises.

## Practical use

Provides starting points for Apple developers evaluating local versus cloud inference, Firebase model integration and Xcode agentic workflows. Individuals can use API keys from Google AI Studio, while enterprises can obtain keys through Gemini Enterprise Agent Platform to use organizational quotas and data privacy parameters.

## Evidence and limitations

The framework integration was a preview at the time and required the operating system versions specified in the article. Lower costs, reduced latency and faster development are official descriptions without quantitative tests in the source; the description of App Check’s abuse protection also does not constitute comprehensive security validation.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/bringing-gemini-models-to-apple-developers)
