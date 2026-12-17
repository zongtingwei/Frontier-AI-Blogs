---
article_id: f8df3e0d3cc81402169f
source_content_hash: 96cbba2543eed33ce86302f7273b9524aa361a5ea752abd6ef1b238021ceaac9
source_summary_hash: bfe322ece05cca24d3707cfa3adf2a7db8c5ca5a48260ab93dd18e1ee8f69e56
generated_at: '2026-12-17T05:41:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑Red achieves significantly higher attack success rates, finding
  success on 84% of scenarios compared to 13% for humans.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:32+00:00'
  input_hash: 6c5a40771a7648f7b8b7232a9ded46cb6c9d13830371cfc496fa596b980bb7af
---

# GPT-Red: Unlocking Self-Improvement for Robustness

OpenAI trained an automated red-teaming model, GPT-Red, via self-play reinforcement learning alongside diverse defender models: the attacker is rewarded for eliciting valid failures (e.g., successful prompt injections), and the defender for repelling attacks while completing its original task. GPT-Red can break nearly every model it was pitted against, including internal and production models up to GPT-5.5; in a test reproducing the Dziemian et al. (2025) indirect prompt injection arena, it achieved an 84% attack success rate on GPT-5.1 versus 13% for human red-teamers. OpenAI reports that adversarial training with GPT-Red reduced failures on the hardest direct prompt injection benchmark by 6x compared to the best production model from four months earlier, with GPT-5.6 Sol showing only a 0.05% failure rate against GPT-Red's direct prompt injections and no impact on general capabilities.

## Practical use

Explains how to scale adversarial data generation via self-play reinforcement learning, integrate a red-team model directly into production model training, and design evaluations of attack transfer and efficiency using real cases (an Andon Labs vending machine agent and a Codex CLI agent across 10 data-exfiltration scenarios).

## Evidence and limitations

All results are OpenAI self-reported, based on internal environments, self-built benchmarks, and specific model versions (GPT-5.1 through GPT-5.6); fixes for the vending machine vulnerability were still being tested at the time. GPT-Red is used internally only and not deployed externally, its generalization is limited to the trained scenario types, and real-world effectiveness may change as new threats emerge.

[Source](https://openai.com/index/unlocking-self-improvement-gpt-red)
