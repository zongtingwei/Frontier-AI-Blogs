# Gemini Decision 2: Multimodal Decision Modeling and Evaluation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

The blog introduces Gemini Decision 2, which takes shared text, image, audio, video, or PDF input and returns probability scores for fixed options in one step, supporting parallel yes/no, multiple-choice, and rubric-scoring questions. Google reports a tied top score of 79 on the Artificial Analysis Decision Index and end-to-end API latency of 120–170 ms; at publication, input cost $0.10 per million tokens and output was free.

## Practical use

It is suited to batch contract and transcript checks, audio-visual judgments, technical grading, agent routing and tool selection, and search or RAG reranking. Billing shared input once per request helps estimate the cost of calls containing multiple questions.

## Evidence and limitations

The score, latency, demonstrations, and Google and early-adopter case studies are company-reported, not independent validation or a guarantee across tasks; claims such as 256K performance are limited to the stated evaluations. Pricing, API access, and enterprise public preview describe the launch state, and the model returns decision scores rather than generating text word by word.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2)
