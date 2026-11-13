---
article_id: 2349adbe13dcaf9dab14
source_content_hash: bc216b7afb32c930a093ab29fa690f2d012823c769da4bc3560081508b98e4b5
source_summary_hash: 8e700f897a5a6c87a4d6c507e88b7a26f7d79f6ccad82778d5707dfa0dfc5b33
generated_at: '2026-11-13T10:50:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These evaluations complement PVT by allowing us to efficiently test
  model behavior more comprehensively
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:16+00:00'
  input_hash: b7ae90c246f21883da6dfe3e67516e5472617ac6768d65bb25586fd5740ca770
---

# Testing and Mitigating Elections-Related Risks

Anthropic combined external experts' policy gap testing with large-scale automated evaluations to check election information accuracy, political fairness, and refusal of harmful requests. To address issues like outdated voting information, the team adjusted system prompts, fine-tuned reward models, and used policy- and query-guided interfaces, then re-ran evaluations; the company reports improved knowledge-cutoff disclosures and recommendations of authoritative sources, and released some evaluation sets.

## Practical use

Offers a workflow for time-sensitive domains—experts find issues, scaled testing follows, interventions are applied, and behavior is re-tested—useful for evaluation set construction and layered safeguards.

## Evidence and limitations

Automatically generated questions contain noise; in EU election question sampling, 89% were judged relevant extensions. Improved behavioral metrics do not mean factual accuracy improved by the same degree, and cross-model comparisons cannot fully isolate the effect of individual interventions.

[Source](https://www.anthropic.com/news/testing-and-mitigating-elections-related-risks)
