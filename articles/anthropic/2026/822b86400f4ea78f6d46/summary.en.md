---
article_id: 822b86400f4ea78f6d46
source_content_hash: e88e8fa0399c3cd0b17f0027952920fd29dbb77cf20c0c92d500ebf3f5d2110b
source_summary_hash: 8101ff3dda23404e83e6ed28b35ce07d237827d5a656f7bb153148fd8e369dc0
generated_at: '2026-12-04T12:16:11+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The Claude API now enforces ramp limits, which cap how fast
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:11+00:00'
  input_hash: e530fb7749114dc46e36ecaa31f2ddd9435f3e500ee2f05d5180a5522081969a
---

# Ramp Limits Added to the Claude API

The changelog announced that the Claude API enforced ramp limits, which capped how quickly usage of a model could grow. They were separate from rate limits and were rolling out to organizations. Cache reads did not count, and the Message Batches API was not subject to ramp limits. After a sharp traffic increase, a request could return a 429 rate_limit_error even while remaining under the rate limits, with ramp_limit_exceeded in error.details.error_code on the Messages API.

## Practical use

Developers can distinguish ramp limiting from ordinary rate limiting and follow the prescribed recovery sequence: wait for the number of seconds in retry-after, keep traffic steady at a level where requests succeed, and then increase traffic gradually.

## Evidence and limitations

The limits were still rolling out to organizations. The post provided no model-specific growth thresholds, formula, or quotas, so it cannot be used to predict exactly when limiting will occur.

[Source](https://claude.com/changelog/claude-api-adds-ramp-limits)
