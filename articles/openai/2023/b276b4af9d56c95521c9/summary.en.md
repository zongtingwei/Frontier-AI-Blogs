---
article_id: b276b4af9d56c95521c9
source_content_hash: a0a7c72473f9be99536b3fc275ade746ea07519c37d1a8a7fcdb6af80e10330b
source_summary_hash: 4f8f66b55929e06d721d4cb65769b00395c02e23bd283726398b009f91862e3c
generated_at: '2026-12-11T03:02:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the resulting model typically performs somewhere between GPT‑3 and
  GPT‑3.5
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:28+00:00'
  input_hash: 24027b953f11851c2122ff957f525cbed4b73dfcf82e53a32757e2b49f2b0b98
---

# Weak-to-strong generalization

OpenAI's Superalignment team introduces its first research direction: using a weak supervisor (analogous to a small model) to supervise a stronger model. In experiments, GPT-2-level models fine-tuned GPT-4 as weak supervisors, with simple methods encouraging the strong model to stay confident and disagree with the weak supervisor when warranted; on NLP tasks the resulting model typically performs somewhere between GPT-3 and GPT-3.5, recovering much of GPT-4's capability. The team concludes that naive human supervision (such as RLHF) may not scale well to superhuman models, but weak-to-strong generalization can substantially improve it.

## Practical use

Helps ML researchers understand the experimental setup, initial results, and open-sourced code for weak-to-strong generalization, plus a $10 million grants program, enabling replication and improvement work in alignment research.

## Evidence and limitations

The method is only a proof of concept and does not yet work on ChatGPT preference data; the setup has important mismatches with truly aligning superhuman models—for example, future models may more easily imitate weak supervisors' mistakes—so the results are preliminary research rather than a solved problem.

[Source](https://openai.com/index/weak-to-strong-generalization)
