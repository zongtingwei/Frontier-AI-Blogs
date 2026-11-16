# How AI can recognize uncertainty and defer to human review

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-08

The blog explains how AI can recognize inputs outside its training distribution through dermatology imaging and content moderation examples. The dermatology research focuses on near-out-of-distribution cases with subtle differences from known categories so that models can defer unfamiliar cases to experts; Perspective research trains the system to flag uncertain comments for prioritized human review, which reportedly enables moderators to correct more than 80% of the mistakes the AI might otherwise make. The article frames uncertainty detection, refraining from guessing, and human escalation as parts of a safety workflow.

## Practical use

The examples offer ideas for designing model abstention, unfamiliar-input detection, and human review queues, especially where errors may affect downstream decisions.

## Evidence and limitations

The result of correcting more than 80% of errors applies to the described Perspective research and cannot be generalized to all models or medical tasks. The blog does not provide quantitative dermatology detection metrics, review workloads, or complete evaluation conditions, nor does it demonstrate elimination of all risks.

[Source](https://blog.google/innovation-and-ai/technology/health/ask-a-techspert-what-does-ai-do-when-it-doesnt-know)
