---
article_id: b5a78c513b9beb66239a
source_content_hash: 6ca04256a29affe9231eef68bf47370d6d0b00e6b0c723db340b93948b6c1751
source_summary_hash: 19e7a1a88583ebfd6a43ba644a0ca9ce0643737a6828bc5aca34dfc9e402459e
generated_at: '2026-11-16T07:19:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we find that the overall agent performance in "environment learning"
  closely follows a log-sigmoid curve
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:20:52+00:00'
  input_hash: cca48b3fbda61a14965058ab04edeabe9757de3b2b77a4cb0d241da9bf1c3f76
---

# EdgeBench: Measuring Real-World Environment Learning and Discovering a New Scaling Law

ByteDance Seed released EdgeBench, an ultra-long-horizon benchmark for real-world environment learning with 134 tasks across six capability areas, each supporting at least 12 hours of continuous interaction. Based on roughly 38,000 hours of interaction, the company reports that agent environment-learning performance overall follows a log-sigmoid curve (mean R² = 0.998) and that learning speed for successive generations of frontier models roughly doubles every three months. At the time of writing, 51 tasks and the full evaluation framework had been open-sourced.

## Practical use

Useful for understanding how to evaluate agents' ability to learn continuously from environment feedback, and the trend of environment-learning speed across model generations; the open-sourced tasks and framework support reproduction and further research.

## Evidence and limitations

The learning-speed finding comes from 2-hour evaluations on 18 initially similar-performing tasks using models released between September 2025 and May 2026, and is a vendor-reported fitted result. The log-sigmoid fit reflects aggregate average trajectories with large per-task variation, so the conclusion does not directly generalize to all tasks or models.

[Source](https://seed.bytedance.com/en/blog/edgebench-measuring-real-world-environment-learning-and-discovering-a-new-scaling-law)
