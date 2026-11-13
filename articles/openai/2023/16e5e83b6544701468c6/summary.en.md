---
article_id: 16e5e83b6544701468c6
source_content_hash: 5fb35c2d1ad11bec5e7d1e045ddcc4faf20277b67f8b1860933ff64fd5941095
source_summary_hash: 14cc1d1b054f18dade4013094a26112542c514b3eeeb4385214116188865d482
generated_at: '2026-11-13T15:45:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We show that active learning leads to a 2.6× improvement in the data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 8ae0407d35fe14aff68da2fd3274af78562e3585767134ce3ad53b985d304a4a
---

# Step-by-Step Verification: Comparing Process and Outcome Supervision for Mathematical Reasoning

The report compares process-supervised reward models (PRMs), which receive feedback on reasoning steps, with outcome-supervised reward models (ORMs), trained only on final answers: large-scale experiments fine-tune GPT-4, keep the answer generator fixed, score solutions by multiplying step-correctness probabilities, and select the highest-scoring candidate without reinforcement learning to improve the generator. Researchers collect and release PRM800K, whose filtered training data contain approximately 800,000 step labels across 75,000 solutions, generally annotated through the first incorrect step; because 4,500 original MATH test questions enter training, evaluation uses a separate random holdout of 500 questions, on which selecting from 1,860 candidate solutions per question yields accuracies of 78.2% for PRM, 72.4% for ORM, and 69.6% for majority voting. To address confounding from different training data in the large-scale experiments, smaller-model experiments use a large PRM to provide synthetic supervision on identical training examples and still find an advantage for process supervision, while active learning that prioritizes high-scoring incorrect solutions is estimated to improve data efficiency by about 2.6×, although this estimate comes from small-scale proxy experiments and applicability beyond mathematics remains uncertain.

## Practical use

The report provides reusable approaches to step labeling, whole-solution scoring, and candidate selection for mathematical solution verifiers. Its public data and same-example supervision comparisons support research on error localization, annotation efficiency, and inference-time search budgets.

## Evidence and limitations

The 78.2% result measures final-answer accuracy after extensive candidate search, not single-generation accuracy or correctness of every reasoning step. Large-scale PRM and ORM training sets differ in size and distribution, small-scale ablations rely on model-generated labels, test-question contamination through pretraining and MathMix cannot be fully excluded, and the report does not establish benefits for reinforcement-learning training or safety across broad domains.

[Source](https://arxiv.org/pdf/2305.20050)
