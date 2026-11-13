---
article_id: 1423c176d4b3c9285ffa
source_content_hash: 38f5d06f6ae4a4d72184c92a024557d4742758040aaa76d446f848c61d432f75
source_summary_hash: d4135dc3f1ede5ce3a7d36f2f019e3a453727117b14054139fe88bf6b8d4145f
generated_at: '2026-11-13T10:48:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the gap between the most- and least-resourced setups on Terminal-Bench
  2.0 was 6 percentage points
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: b6dc7de3a70a811051ae40a8d7d10e1bdeaec7fd7c71351087c83628e71dadbe
---

# Quantifying infrastructure noise in agentic coding evals

Anthropic held models, task sets, and eval frameworks fixed while varying resource allocation, finding Terminal-Bench 2.0 success rates differed by 6 percentage points between strictly constrained and unrestricted setups. Up to roughly a tripling of resource headroom, changes mostly reduced infrastructure errors and stayed within noise; further relaxation enabled more resource-intensive solution strategies, with a smaller improvement also seen in SWE-bench experiments. The article recommends reporting both resource guarantees and hard caps separately, and calibrating the range between them with experiments.

## Practical use

Provides directly actionable methods for reproducing leaderboards, setting container resource limits, and comparing models, reminding evaluators to treat the runtime environment as an experimental variable.

## Evidence and limitations

The threefold-headroom figure is an empirical result from specific experiments and cannot serve as a fixed standard for all evals. Non-Claude models have not been rigorously validated, and effects of time of day and API latency are only observational descriptions.

[Source](https://www.anthropic.com/research/infrastructure-noise)
