# GPT-4: Multimodal Capabilities, Evaluations, and Safety Research

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-14

The article describes GPT-4, a large multimodal model that accepts image and text inputs and emits text outputs, and reports its performance on simulated exams, multilingual and machine learning benchmarks, including roughly the top 10% of test-takers on a simulated bar exam. It covers reinforcement learning from human feedback, safety reward signals, expert adversarial testing, and methods for predicting some loss and code task performance from smaller training runs. At the time, text capabilities were being rolled out gradually while image input access remained limited, and OpenAI Evals was released for developers to build evaluations.

## Practical use

Useful for understanding GPT-4's capability evidence, the division between pretraining and post-training, and how task-based evaluations can track model versions and application performance.

## Evidence and limitations

Benchmark scores do not equate to general human-level ability, and some exam questions had appeared in training data. The model still carries hallucination, reasoning error, bias, and jailbreak risks, and the scaling predictions only cover the measured metrics.

[Source](https://openai.com/index/gpt-4-research)
