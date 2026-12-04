---
article_id: b5da3cadd132af88464a
source_content_hash: c0be08795211d65373cb37847afe5003515e6a1a6a3ceb0da1980f9e28bd0aa5
source_summary_hash: ae67ad66405bee32164aeebf5779e452ccc1fc7ac8fdeb25c1235c4bfcc70426
generated_at: '2026-12-04T12:17:07+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the API retries a declined request on the fallback model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:08+00:00'
  input_hash: f1de44c120a97d210e4ae84cc605d85cb9f83fe7e90b382fd47f81bcb7808200
---

# Automatic fallback model selection by refusal category

Setting fallbacks to default makes the API retry a declined request on the fallback model recommended for that refusal category, so callers do not have to select models or write retry logic. If no fallback is recommended for a category, the refusal stands and no retry occurs.

## Practical use

It simplifies server-side handling of model fallbacks by refusal reason and reduces client-side model mapping and retry code.

## Evidence and limitations

Server-side fallback was in beta, and this mode required the server-side-fallback-2026-07-01 header. The changelog does not list refusal categories, recommended models, or conditions for a successful retry.

[Source](https://claude.com/changelog/fallbacks-default-mode)
