---
article_id: aec54e92a7f337565410
source_content_hash: 98d9ee48f6868fca1789a2d1a5e1c36265387f56db2714139c563e7513d5f090
source_summary_hash: 9c287de96b44312b85024d468ce49551731b56c103b9e5e8f525430627dfd88f
generated_at: '2026-12-17T05:41:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: safe-completion is a new safety-training approach to maximize model
  helpfulness within safety
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:31+00:00'
  input_hash: eb65bffa0a420088554b9a0a599a4edb465bdb864a94db1a9e9acc48a82f5198
---

# From hard refusals to safe-completions: toward output-centric safety training

OpenAI introduced a safe-completion training method in GPT-5 that shifts safety training from setting refusal boundaries based on user input toward focusing on the safety of model outputs. It uses two training parameters: a safety constraint that penalizes responses violating safety policies more heavily as severity increases, and helpfulness maximization that rewards safe responses aligned with user goals or provides informative refusals with safe alternative suggestions. Official reports state that compared with refusal-based training, the method improves both safety and helpfulness on dual-use questions (e.g., fireworks, biology, and cybersecurity) and produces lower severity when errors occur.

## Practical use

Helps readers understand the shift in handling dual-use prompts: from input-level binary refusal to output-level safety control, useful for comparing behavioral differences between safety training approaches (refusal vs. safe-completion).

## Evidence and limitations

Data come from OpenAI's own comparative report (GPT-5 Thinking vs. OpenAI o3), including production model comparisons and controlled experiments, all self-reported; the blog gives no specific scoring numbers and does not cover all risk areas.

[Source](https://openai.com/index/gpt-5-safe-completions)
