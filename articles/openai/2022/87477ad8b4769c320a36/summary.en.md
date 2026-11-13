---
article_id: 87477ad8b4769c320a36
source_content_hash: 251096516a324b4f7b36210058bf7f6182f71cb63984c8bebd7eedc5ede7b86c
source_summary_hash: a138f0891f38ad4df4c984556f1c2d3b007ec7042496b0f7e17870f5e80a3e71
generated_at: '2026-11-13T10:50:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We then train a reward model (RM) on this dataset to predict which
  output our labelers would prefer.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: 1350077f8e027cbc012ae6be89f28502712c3403e0c24aaf4c76065c9cac93f2
---

# Aligning language models to follow instructions

The article introduces InstructGPT: supervised fine-tuning on human demonstrations, then training a reward model on ranked outputs, then optimizing the policy with PPO. OpenAI reports that in API-prompt evaluations labelers preferred the 1.3B-parameter InstructGPT over the 175B-parameter GPT-3, with the former fabricating facts less often and showing slightly lower toxicity; mixing pretraining data during training mitigated some performance losses on academic tasks, and these models were then the API's default language models.

## Practical use

Systematically demonstrates the training pipeline from demonstration data and preference comparisons to reinforcement learning, and offers concrete approaches to mitigating capability loss from alignment training.

## Evidence and limitations

Preference results are shaped by labelers, customer prompts, and English-language cultural background, and do not represent broad population consensus; the models still produce incorrect or harmful content and may be easier to misuse because they follow instructions better.

[Source](https://openai.com/index/instruction-following)
