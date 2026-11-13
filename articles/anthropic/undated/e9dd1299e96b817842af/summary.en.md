---
article_id: e9dd1299e96b817842af
source_content_hash: 8ae55f74de376c7c8fcac5b9da714dd205b370c22ab3635abab624d1598f4c0d
source_summary_hash: c6824391b6a1b2fd2923c03e6f2faaf684a10adc3730187282a8b080cd8a9a2b
generated_at: '2026-11-13T10:51:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This algorithm elicits a pretrained model’s latent capabilities by
  fine-tuning it on its own labeled data alone,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 8fd05607b66ef63d750d455a49578f9999650bd2e3b5b35af8aa3ab0722df88f
---

# Unsupervised Elicitation

The research proposes the Internal Coherence Maximization (ICM) algorithm, which searches for labels using logical consistency and mutual predictability between labels, then fine-tunes using only model-generated labels. Officially reported results: on Llama 3 tasks—math verification, common misconceptions, and preference reward modeling—the method matches dataset-label supervision and exceeds crowdsourced-label supervision. The team also trained a Haiku reward model and assistant, evaluated via Rewardbench and model preferences respectively.

## Practical use

A methodological reference for eliciting capabilities when reliable human labels are hard to obtain, showing an experimental path from unsupervised reward modeling to RL-trained assistants.

## Evidence and limitations

Cannot elicit skills not salient in the pretrained model or arbitrary personal preferences, and relies on many in-context examples, making it unsuitable for long inputs; assistant superiority is judged by preference models and still requires human task descriptions, and superhuman model alignment is not proven solved.

[Source](https://alignment.anthropic.com/2025/unsupervised-elicitation)
