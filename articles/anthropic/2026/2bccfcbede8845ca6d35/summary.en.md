---
article_id: 2bccfcbede8845ca6d35
source_content_hash: 0a363fb403b05e6d33affcea8f4aff9cdcd81e8595c871f38a6d28dd8d48175d
source_summary_hash: 171ee85fbb93c0438c3c3cffc3f665a7834696991bf4d38a546ea9d310350491
generated_at: '2026-11-13T10:45:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We steered by setting goals, making tradeoffs, and approving every
  change.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: f7926c10ef61062b21b0169012ea2d61edea2a8b8848d4c97ff562843b9aa1d5
---

# How we made claude.ai 3x faster in two weeks

Anthropic describes a two-week performance sprint that, per the company, made the web and desktop core experience about 3x faster, with 75th-percentile first-load-to-input time on web dropping from 3.1s to 0.55s. Claude located bottlenecks, built benchmarks, submitted optimizations, and monitored deployments, while humans set goals, made experience tradeoffs, and approved each change. The key method was validating that lab metrics correlated with real-world latency, then locking in gains via CI performance gates, feature flags, gradual rollouts, and production monitoring.

## Practical use

Offers a replicable workflow for AI-assisted performance engineering: define user-journey metrics, validate proxy metrics, then codify confirmed optimizations as automated regression checks.

## Evidence and limitations

Results are from an internal engineering report using the research models and toolchain of the time; the ~3x speedup applies to selected core experiences, not all requests or model generation speed. The article notes the 95th percentile, other journeys, and very long conversations still need improvement.

[Source](https://claude.dev/blog/how-we-made-claude-ai-faster)
