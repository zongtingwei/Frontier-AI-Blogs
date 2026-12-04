---
article_id: 6156d691f052b4f60318
source_content_hash: 4441a4b1d8c8b35f60157dab3ca159ef68414b14631e16460ab76952dbad2a5c
source_summary_hash: 1c2767399bb734082164a864641982d5d859003d9d8212ec46572744ed326e1a
generated_at: '2026-12-04T12:16:40+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Python SDK 1.0 is a breaking release, so check before
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:40+00:00'
  input_hash: 12f377ed088cf4667615590ec699123708ce0a1551c27e4a8064ae11a8923a9e
---

# Python SDK 1.0 Introduces Breaking Changes

Python SDK 1.0 was a breaking release requiring Python 3.10 or later. It moved the HTTP layer from httpx to httpx2, a maintained API-compatible fork, and removed the legacy Text Completions API, the temperature, top_p, and top_k parameters on Messages methods, and the tool runner's client-side compaction_control. Users of httpx-based tracing or mocking tools such as OTel, Sentry, or respx had to call httpx2.alias_httpx() at startup or those tools would silently stop seeing SDK traffic. On the async client, with_raw_response results required await response.parse(), and AnthropicBedrock raised an error without a configured AWS region instead of defaulting to us-east-1.

## Practical use

It provides an upgrade checklist covering interpreter requirements, removed parameters, observability, asynchronous response parsing, and Bedrock region configuration.

## Evidence and limitations

The announcement points to a migration guide but does not reproduce its complete snippets, compatibility tests, or performance results; dependencies and application behavior still require testing.

[Source](https://claude.com/changelog/python-sdk-1-0)
