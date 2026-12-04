---
article_id: 5b3eedeff723719e2c9a
source_content_hash: 902deba93d8a72781616f39e1d0d7fe396cfa1098b7a5a99a9d694674f00e74e
source_summary_hash: e2c667fb78474efbd91421260978b42967d3f59aecc14c78b9e91defe1fd1622
generated_at: '2026-12-04T12:17:08+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Cache reads on Claude Sonnet 5.5 now cost $0.10 per
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:08+00:00'
  input_hash: 1cce0911e2d52be6d3eff84ed93f0ec5eaf8134fbe44013f4f66b4e7fd9b1809
---

# Cache Reads on Claude Sonnet 5.5 Cost Half as Much

The blog states that cache reads on Claude Sonnet 5.5 were reduced from $0.20 to $0.10 per million tokens. Because long agent conversations read from the cache on every turn, the official estimate is that Sonnet 5.5 runs about 20% cheaper on most agentic work.

## Practical use

This supports recalculating the cost of agent workloads that rely on long-context caching and isolating the effect of cheaper cache reads on the overall budget.

## Evidence and limitations

The reduction applies only to Sonnet 5.5 cache reads, not to other token charges or models. The roughly 20% figure is an official generalized estimate for most agentic work, and actual savings depend on the share of cache reads.

[Source](https://claude.com/changelog/sonnet-5-5-cache-read-price-cut)
