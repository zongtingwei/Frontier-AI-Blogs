# Step-by-Step Verification: Comparing Process and Outcome Supervision for Mathematical Reasoning

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/fbd170e2042c32950c3fe97d3a558d89e8a8dffaadc942e774ccb4b751abc123.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-05-31

The report compares process-supervised reward models (PRMs), which receive feedback on reasoning steps, with outcome-supervised reward models (ORMs), trained only on final answers: large-scale experiments fine-tune GPT-4, keep the answer generator fixed, score solutions by multiplying step-correctness probabilities, and select the highest-scoring candidate without reinforcement learning to improve the generator. Researchers collect and release PRM800K, whose filtered training data contain approximately 800,000 step labels across 75,000 solutions, generally annotated through the first incorrect step; because 4,500 original MATH test questions enter training, evaluation uses a separate random holdout of 500 questions, on which selecting from 1,860 candidate solutions per question yields accuracies of 78.2% for PRM, 72.4% for ORM, and 69.6% for majority voting. To address confounding from different training data in the large-scale experiments, smaller-model experiments use a large PRM to provide synthetic supervision on identical training examples and still find an advantage for process supervision, while active learning that prioritizes high-scoring incorrect solutions is estimated to improve data efficiency by about 2.6×, although this estimate comes from small-scale proxy experiments and applicability beyond mathematics remains uncertain.

## Practical use

The report provides reusable approaches to step labeling, whole-solution scoring, and candidate selection for mathematical solution verifiers. Its public data and same-example supervision comparisons support research on error localization, annotation efficiency, and inference-time search budgets.

## Evidence and limitations

The 78.2% result measures final-answer accuracy after extensive candidate search, not single-generation accuracy or correctness of every reasoning step. Large-scale PRM and ORM training sets differ in size and distribution, small-scale ablations rely on model-generated labels, test-question contamination through pretraining and MathMix cannot be fully excluded, and the report does not establish benefits for reinforcement-learning training or safety across broad domains.

[Source](https://arxiv.org/pdf/2305.20050)
