---
article_id: 9de9666d511a8697c912
source_content_hash: b819957b4016244419b6d49e114ed796c79b73363da391bfea16b23b3eb821e8
source_summary_hash: aa527218faabd8660c06ae5b8e0edc368973458dece000380d67735e0ae25e3f
generated_at: '2026-11-13T10:48:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: under the constraints of the take-home test, we no longer had a way
  to distinguish
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: 333a17a545a589108e2294cb4b41fb291d09cb1d26a8d4ac523e63aa38ea3770
---

# Designing AI-resistant technical evaluations

The article recounts three iterations of Anthropic's performance engineering hiring exercise: candidates first optimized programs on a simulated accelerator, but as Claude improved, timed scores no longer distinguished the strongest candidates from the model. After trying harder optimization problems, the authors moved to novel puzzles built on a highly restricted instruction set and incorporated judgment about when to invest in debugging tools. They also released the original problems, noting that under untimed conditions the best human solutions still beat the model results reported in the piece.

## Practical use

Provides calibration ideas for AI-assisted technical hiring, reminding designers to check model baselines, time budgets, tool-use judgment, and real-world job representativeness simultaneously.

## Evidence and limitations

Evidence comes from a single team's hiring and internal model testing; some results depend on manual prompting, thinking budgets, and the run harness, the new problems' effectiveness shows only early signs, and some work realism was sacrificed.

[Source](https://www.anthropic.com/research/AI-resistant-technical-evaluations)
