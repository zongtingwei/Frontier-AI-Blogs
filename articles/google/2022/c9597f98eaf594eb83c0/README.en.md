# Dynamic Language Understanding: Adapting to New Knowledge in Parametric and Semi-Parametric Models

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-26

This DeepMind blog post describes two works: the StreamingQA benchmark, built on 14 years of time-stamped news articles with human-written and automatically generated questions, studies how parametric and retrieval-augmented semi-parametric QA models adapt to new knowledge. Results show parametric models can be updated without full retraining while avoiding catastrophic forgetting; semi-parametric models adapt rapidly by adding new articles to the retrieval space, but models with outdated underlying LMs underperform those with retrained LMs. A second work combines a few-shot prompted large language model with Google Search for open-domain QA, without finetuning or extra parameters, and web-conditioned LMs surpass closed-book models of similar or even larger size on open-domain QA.

## Practical use

Provides a new benchmark and method ideas for evaluating temporal generalization and knowledge updating: StreamingQA suits testing QA models' adaptation over time, and the few-shot-plus-retrieval recipe can be applied to many LMs without finetuning.

## Evidence and limitations

Conclusions are based on news corpora and the model setups of the time; the few-shot retrieval approach depends on Google Search quality and reflects results reported at blog time; findings such as outdated models performing worse apply to the tested architectures and should be extrapolated cautiously.

[Source](https://deepmind.google/blog/dynamic-language-understanding-adaptation-to-new-knowledge-in-parametric-and-semi-parametric-models)
