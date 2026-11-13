---
article_id: d1359f03b307a430891a
source_content_hash: 185e7f661a8544da9b41ab90685a0b2bc10b133d9c984933ed38b8475b5f1f05
source_summary_hash: e34bf0d5186a29d1a1f892ecc406c97d52ac49649128c60475f4ac6be02b24a9
generated_at: '2026-11-13T10:50:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Unless otherwise specified, we evaluated o1 on the maximal test-time
  compute setting.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: dd6fbbb8bef1ab1bb95488fff368f721d575ed7193aaffe6260102c396656736
---

# Learning to reason with LLMs

OpenAI's o1 is trained with large-scale reinforcement learning and can reason internally before answering, with performance improving as both training and test-time compute increase. Official evaluations show o1 outperforming GPT-4o on math, coding, and science QA, with roughly 74% on AIME in a single pass, improvable via multi-sample consensus and reranking; the article also discusses reasoning's role in safety behavior and the decision to show users only reasoning summaries.

## Practical use

Helps readers understand test-time compute scaling and distinguish single-pass, multi-sample selection, and specialized coding-training effects when comparing models.

## Evidence and limitations

Most o1 results use the maximal test-time compute setting and cannot be compared directly at arbitrary cost conditions; GPQA performance does not mean across-the-board superiority over PhDs, and the specialized IOI model is not the general o1. The original page notes related models have been retired or deprecated.

[Source](https://openai.com/index/learning-to-reason-with-llms)
