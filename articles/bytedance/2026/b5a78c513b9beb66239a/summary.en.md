---
article_id: b5a78c513b9beb66239a
source_content_hash: 6235632dcf8103cbff0c6491f940c7bab5267acf2b106d961f55b24b63f7c710
source_summary_hash: 0668850e818b36ed768e02b6961165f8f21e63efdae8771653e0a51e8ed322c1
generated_at: '2026-12-16T12:53:58+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The benchmark comprises 134 realistic and diverse tasks spanning six
  major capability domains
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:58+00:00'
  input_hash: 145132f4336590be73da3d6525d14cfadb308e937ca0a2af2a155cd722521181
---

# EdgeBench: Long-Horizon Environment Learning and an Empirical Scaling Pattern

EdgeBench evaluates agents' ability to learn continuously from environmental feedback using 134 realistic tasks across six domains. Each task supports at least 12 hours of operation, and 51 tasks plus the full evaluation framework were open-sourced. Approximately 38,000 interaction hours showed that aggregate performance followed a log-sigmoid curve with mean R² of 0.998. A separate two-hour evaluation on 18 tasks with similar initial performance, covering models released from September 2025 to May 2026, reported learning speed approaching a doubling every three months among then-frontier models.

## Practical use

Researchers can distinguish one-shot problem solving from feedback absorption and strategy revision, and use the open tasks and framework to study learning curves in long-horizon, open-ended environments.

## Evidence and limitations

The close fit describes averaged empirical results across repeated runs of 134 tasks; it does not establish that every task or environment follows the same law. The doubling trend is limited by the 18 selected tasks, two-hour window, and tested model generations, and should not be directly extrapolated.

[Source](https://seed.bytedance.com/en/blog/edgebench-measuring-real-world-environment-learning-and-discovering-a-new-scaling-law)
