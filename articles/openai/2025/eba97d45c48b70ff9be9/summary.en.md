---
article_id: eba97d45c48b70ff9be9
source_content_hash: dae5c70f150980034b302822f1719c99d7020a7da30ff6f4a720f26b995294f5
source_summary_hash: e189d7adbb15d2dae94fefe42bfadefa8965b007cc104ae61b27f1a922bc459c
generated_at: '2026-12-23T01:40:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Built in partnership with 262 physicians who have practiced in 60 countries,
  HealthBench includes 5,000 realistic health conversations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:44+00:00'
  input_hash: 2aaa386533adb62e3e2c94cd503416b3d0b5e991e6fa42bc78233a8bffda3485
---

# Introducing HealthBench

OpenAI introduces HealthBench, a healthcare AI benchmark built with 262 physicians who have practiced in 60 countries. It contains 5,000 multi-turn, multilingual realistic health conversations, each with physician-written rubrics totaling 48,562 items, scored by a model-based grader (GPT-4.1). Conversations span seven themes (emergencies, handling uncertainty, global health, etc.) with rubrics graded on accuracy, communication quality, context-seeking, and other axes; official results report o3 outperforming Claude 3.7 Sonnet and Gemini 2.5 Pro, and GPT-4.1 nano beating August 2024 GPT-4o at 25x lower cost. Two variants are also released: HealthBench Consensus (3,671 examples validated by multiple-physician consensus) and HealthBench Hard (1,000 examples where current frontier models still perform poorly); the benchmark and data are open on GitHub.

## Practical use

Developers can use the open benchmark to quantify model performance in medical scenarios, and researchers can use the themes, axes, and Consensus/Hard subsets to locate weaknesses (e.g., performance when context is missing, and worst-of-n reliability), with official scores serving as comparison baselines.

## Evidence and limitations

Scores come from a model-based grader (GPT-4.1); meta-evaluation shows its agreement with physicians is close to physician-physician agreement, but it remains automated model scoring rather than per-item human judgment. Conversations are synthetically generated with human adversarial testing to simulate real usage rather than real clinical data, and high benchmark scores do not imply clinical safety or efficacy; even the newest models reportedly have substantial room to improve on seeking context for underspecified queries and worst-case reliability.

[Source](https://openai.com/index/healthbench)
