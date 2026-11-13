---
article_id: 38a77e414481d7ac19db
source_content_hash: 8601435304db925a526ea8bde4ef7912ec9f240730f71b2f7d543d073459200f
source_summary_hash: 6ee0dcf9fbba00f1910531ae8623999a0b984ee25ce24fd8fa231c0fe55f51e6
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Together, these estimators allow us to easily analyze how the true
  objective varies
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: fe36dfd5ba1ba4272b6955c805fb9ebebfd9b874395215a4308a2025aa15f965
---

# Measuring Goodhart's law

The article treats reward models as proxies for the true objective and analyzes why over-optimizing the proxy score can hurt actual performance, using best-of-n sampling to build a measurable research setup. The authors introduce estimators that weight by proxy ranking to estimate true gains and reuse samples to compare different sampling counts, using KL divergence to measure optimization strength. Drawing on WebGPT and summarization experience, they discuss trade-offs between reranking and reinforcement learning in optimization effect and compute cost.

## Practical use

Helps readers design experiments that track proxy score, true evaluation, and optimization strength simultaneously, and understand why increasing sampling or training intensity does not necessarily improve the actual objective.

## Evidence and limitations

The analysis assumes access to the true objective and does not address distortion in human preferences themselves; best-of-n's optimization strength grows only logarithmically with sampling count, and the empirical thresholds in the paper do not directly generalize to other tasks.

[Source](https://openai.com/index/measuring-goodharts-law)
