---
article_id: 3375c5d27d9b2838217a
source_content_hash: 6552aa066373124c6936e86bc636c6c2341790200ee35647888fc98b1f7aa276
source_summary_hash: b0d08fa6115cc4b5d2d4221b1a3c62902bc22fc45da71f56fd5374a1989efb98
generated_at: '2026-12-01T04:38:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: passes a simulated bar exam with a score around the top 10% of test
  takers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:39:31+00:00'
  input_hash: c1e45b34872e27d3cedb697a2935982545946a229ebb6a6c2c45d44b40cd14c1
---

# GPT-4 Release: Multimodal Large Model and Evaluation Results

OpenAI released GPT-4, a multimodal large model that accepts image and text input and outputs text. The official report claims human-level performance on many professional and academic exam benchmarks, scoring around the top 10% on a simulated bar exam versus roughly the bottom 10% for GPT-3.5, and outperforming GPT-3.5's English MMLU score on translated versions in 24 of 26 languages. After six months of alignment iterations based on adversarial testing, the model scored 40% higher than GPT-3.5 on factuality evaluations and showed an 82% lower tendency to respond to disallowed content; text input was available via ChatGPT Plus and the API, image input was a research preview, and the OpenAI Evals evaluation framework was open-sourced.

## Practical use

Documents GPT-4's officially reported capability benchmarks, multilingual performance, and safety mitigations at launch, plus API pricing ($0.03 per 1K prompt tokens for 8K context); OpenAI Evals can be used to build custom evaluation benchmarks and track model performance across versions.

## Evidence and limitations

A small number of exam benchmark questions were seen during training; OpenAI says results remain representative but not fully clean, and factuality and safety improvements come from OpenAI's internal evaluations. The model still hallucinates, makes reasoning errors, and its calibration degraded after post-training, and the training predictability analysis was extrapolated from models with 10,000x less compute—an OpenAI self-reported method.

[Source](https://openai.com/index/gpt-4-research)
