---
article_id: b6a5fdb87e9fa85c46b6
source_content_hash: ddca29e5e9d40524d8c8dddc18cbc603a634e85ea4f074ecb886c9e4d2b05b0c
source_summary_hash: 6a0019ab18e86bb29454e90725ecaf5b6a4e520170f293b90985eec315814f61
generated_at: '2026-12-18T01:59:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: process supervision leads to significantly better performance, even
  when judged by outcomes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:39+00:00'
  input_hash: f7ceb430707faed81e2be806de45bfbe318fde6b55e72076015a083eb62df3ab
---

# Improving Mathematical Reasoning with Process Supervision

OpenAI describes reward models trained with process supervision—rewarding each correct step in a reasoning chain rather than only the final answer—which achieved state-of-the-art math problem-solving performance on the MATH dataset at the time. Comparative experiments showed the process-supervised reward model outperformed outcome supervision, and the gap widened as the number of candidate solutions per problem increased. The blog argues process supervision in math carries a negative alignment tax, being both safer and higher-performing.

## Practical use

Useful for understanding the experimental comparison between process and outcome supervision, the evaluation method (ranking candidate solutions by reward model and measuring final-answer accuracy), and a publicly released process supervision dataset for research on reward models and alignment.

## Evidence and limitations

Results were measured only in the MATH math domain, and the blog states it is unclear whether they generalize beyond math; the alignment advantage is the authors' opinion, and evaluation based on reward-model-ranked candidate accuracy does not reflect general capability.

[Source](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision)
