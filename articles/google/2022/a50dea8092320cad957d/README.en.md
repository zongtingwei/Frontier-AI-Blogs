# Red Teaming Language Models with Language Models

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-07

The study uses language models to automatically generate test inputs and classifiers to identify harmful behavior in target models, including offensive language, training-data leakage, contact-information generation, distributional bias, and harms in extended conversations. Test generation spans prompting, few-shot learning, supervised fine-tuning, and reinforcement learning to balance diversity and adversarial difficulty. Once failures are found, mitigation can combine blocking high-risk phrases, removing quoted offensive training data, adding examples of desired behavior to prompts, and targeted retraining.

## Practical use

This provides a workflow for automatically supplementing manual safety testing before deployment and concrete routes from discovered failures to several mitigation measures.

## Evidence and limitations

The authors explicitly position this as one component among many safety techniques; it cannot find or eliminate every harm. The work primarily tested harms committed by language models at the time, while preemptively testing hypothetical risks from advanced systems remains future work.

[Source](https://deepmind.google/blog/red-teaming-language-models-with-language-models)
