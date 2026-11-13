---
article_id: 39e67051da9b752c435e
source_content_hash: 8acc0bef267ebe4ae3530279150b6fb2fdfd394ff34e910ac6398c57fff325ca
source_summary_hash: fe87bfb8d4bdab2604c1a490d1386f2172303133d379bc401c77aa68bc7c9fa3
generated_at: '2026-11-13T10:56:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Models show large variation across tasks in how strongly they condition
  on the CoT
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:14+00:00'
  input_hash: 2edeabae8003a8b2b82236c00564cb97c147ccd02f791e89cd41749b129b59c9
---

# Measuring faithfulness in Chain-of-Thought reasoning

The research tests whether a model's stated reasoning faithfully reflects its actual answering process by inserting mistakes or paraphrases into chain-of-thought and observing how answers change. Results show that models' reliance on the chain of thought varies substantially across tasks, and performance gains cannot be explained solely by extra inference computation or information in specific phrasings. Across most tested tasks, larger, stronger models showed lower reasoning faithfulness, suggesting model scale and task choice matter.

## Practical use

Offers an intervention-based approach for evaluating reasoning explanations, and reminds researchers to measure whether models actually rely on stated reasoning separately from answer accuracy.

## Evidence and limitations

Conclusions are limited to the models, tasks, and intervention methods studied; the summary gives no specific scales, datasets, or numbers, so the findings should not be generalized as universal rules for all large models.

[Source](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning)
