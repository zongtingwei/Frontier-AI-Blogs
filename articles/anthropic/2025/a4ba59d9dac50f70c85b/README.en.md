# Persona Vectors: Monitoring and Controlling Language Model Character Traits Through Activation-Space Vectors—Technical Report

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/2879ae0f9592d6b961ba13da7cfe43c6102774346b4fa60f22eb848e729c7b88.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-05

The report proposes an automated pipeline that takes a natural-language description of a trait, such as evil, sycophancy or hallucination, uses Claude 3.7 Sonnet to generate contrasting system prompts and evaluation questions, and extracts a persona vector—a linear direction in activation space—from the difference between mean activations for responses that express or do not express the trait. Experiments on Qwen2.5-7B-Instruct and Llama-3.1-8B-Instruct show that steering along these vectors can increase or decrease the corresponding trait, that the final prompt token's activation projection correlates with subsequent response trait scores at r=0.75–0.83, and that fine-tuning-induced activation shifts correlate with changes in trait expression at r=0.76–0.97; GPT-4.1-mini assigns trait scores with approximately 94.7% agreement with human reviewers. Suppressing a vector after fine-tuning can mitigate persona drift but may hurt MMLU performance, whereas preventative steering—steering positively along the vector during training—better limits trait acquisition while preserving general capabilities; training-data projection difference predicts post-fine-tuning trait expression and identifies individual examples in real datasets such as LMSYS-CHAT-1M that induce problematic traits, including some missed by LLM-judge filtering.

## Practical use

The report explains how linear directions in activation space relate to model personality and provides methods for monitoring persona drift, mitigating it after fine-tuning, applying preventative steering and screening training data. Code in safety-research/persona_vectors offers implementation guidance for alignment and interpretability research.

## Evidence and limitations

Results cover only two medium-sized open-source chat models, Qwen2.5-7B-Instruct and Llama-3.1-8B-Instruct, and three main traits plus four additional traits in the appendix; the supervised pipeline requires predefined traits that system prompts can elicit, and its LLM-judge, single-turn evaluations may not represent real multi-turn deployment. Projection-difference screening is computationally expensive because it requires generating a base-model response for every example, while monitoring correlations mainly distinguish prompt types and are less reliable for subtle behavioral changes.

[Source](https://arxiv.org/pdf/2507.21509)
