---
article_id: 3b94ff52b57dc77340bd
source_content_hash: d51a4f993a29e8c1e7829e99ee2e2bb366206203a4da2e10efdb3726556463c0
source_summary_hash: f71fc4079ac5b1730ff7959cce977b6a37dc47cda6c14a1c59a3d888a50feede
generated_at: '2026-11-13T10:56:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When we prompt the model to consider a particular country's perspective
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:59:30+00:00'
  input_hash: 46e6a06cad7d61a48009eaf4d6b764b7f1395d655d06c0c0aea8819a8b89d82d
---

# Towards measuring the representation of subjective global opinions in language models

The authors built GlobalOpinionQA from cross-national surveys and defined metrics comparing model answers to human answers by country. Experiments on a model trained with Constitutional AI found that its default answers align more with opinions from the US and some European and South American countries. Prompting for a specific country's perspective shifts answers but can introduce harmful cultural stereotypes, and translating questions into a target language does not necessarily make answers closest to that language's speakers.

## Practical use

Provides a reusable dataset and evaluation approach for probing a model's default value orientation, country-perspective prompting, and multilingual outputs.

## Evidence and limitations

The abstract reports experiments on only one model; similarity to survey answers does not imply full representation of a country's population and cannot directly measure correctness or fairness of opinions.

[Source](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)
