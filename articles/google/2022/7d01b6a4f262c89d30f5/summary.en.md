---
article_id: 7d01b6a4f262c89d30f5
source_content_hash: b566add752f8a40dd2409bd8b086c88fa534674a8824f201e19c45c2368b14c0
source_summary_hash: 39c9a674fd269432ec0dc5583fefdca84ff84d5e696f7fab9c73182ed267d819
generated_at: '2026-11-16T15:50:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sparrow is preferred more often than baselines while being more resilient
  to adversarial
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T16:00:42+00:00'
  input_hash: 9371d1e972f23d89ae1ce068e794d1ddcf2fc083a55fa3a6ff0bffc86c32ce9e
---

# Improving alignment of dialogue agents via targeted human judgements (Sparrow technical report)

The report introduces Sparrow, an information-seeking dialogue agent built on Dialogue-Prompted Chinchilla 70B and trained with RLHF to be more helpful, correct, and harmless. Two key designs: splitting dialogue requirements into 23 natural-language rules (e.g., no stereotypes, no financial advice) that raters evaluate item by item to train rule-conditioned reward models, and letting the model generate search queries and cite Google results as inline evidence. RL uses A2C with self-play, human and LM red-team data, jointly optimizing a preference reward model and rule reward model, plus reranking of 8 sampled responses at inference. With RL plus reranking@8, 78% of evidence on factual questions was judged supporting and reasonable; rule violations under human adversarial probing dropped to 8%, the model beat prompting baselines in three preference comparisons, and matched GopherCite on single-turn QA. The rule-conditioned classifier achieved AUC 0.85 vs 0.77 for a general safety classifier, but RL fine-tuning increased distributional bias (Winogender score rose from 0.06 to 0.10, and BBQ ambiguous-question bias rose in 10 of 11 categories).

## Practical use

Details a concrete multi-objective RLHF implementation: rule-conditioned reward models, dialogue self-play RL, inline evidence retrieval, and test-time reranking, plus data collection protocols for adversarial probing and preference evaluation. Its bias analysis distinguishing instance harms from distributional harms is directly useful for designing dialogue-agent safety evaluations.

## Evidence and limitations

Results are DeepMind's own human evaluations; the 23-rule set does not fully cover the harm space, and violations for some rules (stereotypes, medical/legal advice, micro-offenses, insults) did not significantly improve, attributed to search results supporting violating content, limited annotation data, and rater bias. Support ratings do not verify factual correctness, correctness evaluations were small and non-adversarial and annotated by the authors rather than an independent party; scalability of the rule-conditioned reward model and low inter-annotator agreement on some rules (Krippendorff's alpha) remain open; the model is a 2022 research prototype, not deployed as a product.

[Source](https://arxiv.org/pdf/2209.14375)
