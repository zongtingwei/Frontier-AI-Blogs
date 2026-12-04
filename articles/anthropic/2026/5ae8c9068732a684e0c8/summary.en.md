---
article_id: 5ae8c9068732a684e0c8
source_content_hash: f4d3289b5284b1424b6851693c1b1a48a01e50e793a07c829d97cb00bf4989c8
source_summary_hash: 42004c37749e66028b060d80b33c52b3d7d67cc87e36a01d52ae897cf6ee6238
generated_at: '2026-12-04T12:17:37+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It also reports how many tokens missed the cache, so finding
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:37+00:00'
  input_hash: 99531595cbae37f8ffc9de7346967f6dc0573b18ec619a17b25e512edd288480
---

# Cache Diagnostics Explains Why a Prompt Cache Missed

The post announced that passing diagnostics.previous_message_id in a Messages request made the API return a cache_miss_reason, indicating whether the model, system prompt, tools, or messages had changed since the previous turn. It also reported how many tokens missed the cache. The feature was in public beta and required the cache-diagnosis-2026-04-07 header.

## Practical use

This can help developers identify the source of cache invalidation in long prompts and use the missed-token count to inspect request changes instead of guessing.

## Evidence and limitations

It was a public beta at the time, and the post did not provide measured improvements in cache hit rates or cost savings.

[Source](https://claude.com/changelog/cache-diagnostics-beta)
