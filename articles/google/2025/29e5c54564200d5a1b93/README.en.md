# AligNet Brings Visual Model Representations Closer to Human Conceptual Structure

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-11

The researchers first froze SigLIP-SO400M and trained a small regularized adapter on THINGS human odd-one-out judgments to create a teacher. The teacher then generated AligNet using one million images, enabling full fine-tuning of student models without the overfitting and forgetting caused by direct tuning on the small human dataset. The team reports closer agreement with human judgments on multi-arrangement, the new Levels dataset, and other tasks, better few-shot learning and distribution-shift performance, and decision uncertainty correlated with human response times.

## Practical use

The method shows how synthetic human-like judgments can scale small cognitive-science datasets and reorganize visual representations, supporting research on conceptual hierarchies, generalization, and human-model disagreement.

## Evidence and limitations

The findings apply to the stated models, datasets, and tasks and do not establish that all vision systems will become more human-like or reliably perform in real-world settings. Teacher-generated data may inherit teacher biases, and the blog body does not quantify the individual improvements.

[Source](https://deepmind.google/blog/teaching-ai-to-see-the-world-more-like-we-do)
