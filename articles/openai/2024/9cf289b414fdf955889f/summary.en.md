---
article_id: 9cf289b414fdf955889f
source_content_hash: c2ccba2393526b39a04de6ec0ce2be2bb1a426ad50f41a2d09ffa1d80a19ef39
source_summary_hash: 39836b7a4d4a6ea5b2dc184bd7ef77e83ae9f26daa227ac46db06886b00185e2
generated_at: '2026-12-19T06:35:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: directly teaches reasoning LLMs the text of human-written and interpretable
  safety specifications
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:17+00:00'
  input_hash: e08ff8e87ed97c0eacfd559c6f15bc94e890dd8e0fc187b0c7ac58d681c0f5b7
---

# Deliberative Alignment: Reasoning Enables Safer Language Models

OpenAI describes deliberative alignment, a training method for its o-series models in which the model directly learns human-written safety specification text and, at inference, reasons via chain-of-thought that cites relevant safety policies before answering. Training starts from a helpfulness-only base model, then uses automatically generated policy-citing chain-of-thought data for SFT, followed by reinforcement learning with a reward model that can access safety policies, with no human-labeled CoT or answers needed. OpenAI reports that o1 outperforms GPT-4o, Claude 3.5 Sonnet, and Gemini 1.5 Pro on internal and external safety benchmarks such as StrongREJECT and XSTest, improving both on reducing harmful responses and avoiding over-refusal.

## Practical use

Useful as a reference for a safety alignment pipeline that needs no human-labeled CoT: direct instruction from specification text, data construction via inserting then removing a system prompt, and the two stages of SFT plus policy-aware reward model RL—relevant when designing specification-based reasoning safety training.

## Evidence and limitations

Results are based on OpenAI's own internal and external benchmark evaluations and illustrative examples at publication time, i.e., self-reported by the model provider; generalization to out-of-distribution scenarios comes from the reported evaluations, with no independent verification of real-world deployment effectiveness or long-term robustness.

[Source](https://openai.com/index/deliberative-alignment)
