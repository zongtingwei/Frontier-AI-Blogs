---
article_id: 03121c8057d1d79f1af1
source_content_hash: 6357d41f0c10f58dc2f0afa851b31d892a09b6c323fa5633c0860a75575816d3
source_summary_hash: 2e0f4c0fe107a49915876b90680ae1be30a10522dafe5c3b8c61b40ea31520f4
generated_at: '2026-11-13T10:50:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Now, when you set a cache breakpoint, Claude automatically reads from
  your longest previously cached prefix.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 9c51fc3843063b25091215d72d41576e33c30af948635b1730758518d1a54ae4
---

# Token-saving updates on the Anthropic API

The article describes API efficiency updates for Claude 3.7 Sonnet: cache-read tokens no longer count against per-minute input limits, cache management automatically reads from the longest previously cached prefix, and output limits remain unchanged. Anthropic reported that the beta-efficient tool use could cut output tokens by up to 70%, with early users averaging 14% savings. A new text editor tool supports partial edits, aiming to reduce token usage and latency in document and code collaboration.

## Practical use

Offers optimization directions for applications that reuse long contexts, make frequent tool calls, or do partial text edits, and helps distinguish input throughput limits from output token costs.

## Evidence and limitations

The savings figures are official ceilings or early-user averages and are not guaranteed for every workload; model support, platform coverage, and beta request methods reflect the state at the time.

[Source](https://claude.com/resources/articles/token-saving-updates)
