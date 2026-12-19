---
article_id: 30bc467cf00aa22895aa
source_content_hash: 71cf53ba942bcf2d6f27243d178fa542b88e65b6d799852a22185e25bb1103c3
source_summary_hash: 62dd245f02985df432b93a82f5ab4f67b8600864284646a9b8ca72d06c337897
generated_at: '2026-12-19T06:34:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: optimized it to 97% of roofline in 28 hours
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:29+00:00'
  input_hash: 7a50283f787619357afa4dd4ff4124914d996ae42559e0a157e9f2c2e5656f2a
---

# From better models to faster inference with Etched

The blog describes a collaboration between OpenAI and Etched in which a model, given only Etched's programming model and architecture documentation (an architecture not in its training data), wrote a numerically accurate Kimi-K3 Gated MLA kernel within 28 hours and optimized it to 97% of roofline. Building on an implementation already optimized by engineers and AI agents, the model raised per-chip prefill throughput for Kimi-K3-2.8T by 14.2% in 30 hours, and improved DeepSeek-V3.1 671B decode performance by 27%, 49%, and 116% at concurrency C=1, C=16, and C=256 respectively; the Kimi KDA Decode kernel improved 21.25% at concurrency 8.

## Practical use

Useful for understanding the concrete process and quantified results of using AI models to automatically develop and optimize inference kernels for new hardware, for assessing generalization across heterogeneous compute platforms, and as a reference benchmark for improving kernel engineering productivity.

## Evidence and limitations

Results are based on Etched hardware and the specific model version at the time of the blog post, with figures per the official report; optimization depended on measured feedback, and the findings are early demonstration results without long-term validation in training or production environments.

[Source](https://openai.com/index/faster-inference-with-etched)
