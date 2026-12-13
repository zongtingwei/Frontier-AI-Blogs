---
article_id: 47fb1c35deeeb68f8c1d
source_content_hash: e1929e1767d2fc621a222d407300ab48ebfc48f3cbf143efae61a6ca64083f8b
source_summary_hash: 248031ae942d1ea56a62f52f85da147098cd8cc96ce0f5f41f24a7dc14a7f05a
generated_at: '2026-12-13T12:40:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we developed a new series of demonstrations and evaluations that assess
  AI models’ ability
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:27+00:00'
  input_hash: 133703a7d3da5d02c0f6fab0cad8487ab50317e0e13514ad5e6850600f0f6a24
---

# Project Pilot: Can AI control a drone?

Anthropic and Andon Labs ran Project Pilot, testing whether AI models can control a quadrotor drone to locate and track a designated person indoors, and released the Drone-Bench benchmark. The benchmark splits the task into five subtasks (reconstruction, localization, navigation, detection, tracking) with an algorithm written by a human-AI team as baseline, evaluating 15 models from three developers. Newer models improved step by step; the best, Claude Fable 5, beat the baseline on all subtasks except reconstruction and outperformed it on real-drone end-to-end detection and tracking, but could not autonomously navigate across rooms due to accumulating reconstruction error—exceeding the baseline on only three of five average scores.

## Practical use

Shows how to decompose drone surveillance tasks into reproducible evaluations and reveals specific strengths and weaknesses of frontier models in hardware control; useful for benchmark design and reliability metrics (gap between average and best single-run scores) for AI robot control.

## Evidence and limitations

Experiments have clear limits: slow drone flight, testing only in a single office floor with few people, no outdoor or crowd testing, and the baseline is neither the human floor nor the ceiling of human-AI collaboration. Andon Labs ran the evaluation without Anthropic touching Drone-Bench; results reflect model capability at evaluation time and cannot be directly extrapolated to real operational scenarios.

[Source](https://www.anthropic.com/research/project-pilot)
