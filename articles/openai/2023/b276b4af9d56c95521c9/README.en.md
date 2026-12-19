# Weak-to-Strong Generalization

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-14

This blog introduces OpenAI's Superalignment team research on whether a weak supervisor (e.g., a GPT-2-level model) can elicit stronger models' capabilities. In experiments, a GPT-4 model fine-tuned with GPT-2-level supervision, using simple methods that encourage the strong model to stay confident and disagree with the weak supervisor when warranted, typically performed between GPT-3 and GPT-3.5 on NLP tasks, recovering part of GPT-4's capabilities. OpenAI notes the method is a proof of concept that does not yet work on ChatGPT preference data, and released open-source code plus a $10 million grants program to support related research.

## Practical use

Readers learn the experimental setup, main results, and limitations of weak-to-strong generalization, useful for assessing whether human-feedback-based alignment scales to superhuman models; researchers can reproduce the experiments using the released open-source code.

## Evidence and limitations

The results come from OpenAI's officially reported NLP benchmark experiments and the method is a proof of concept that failed on ChatGPT preference data. The current weak-model-supervising-strong-model setup differs from aligning truly superhuman models, so the findings do not mean superintelligence alignment has been solved.

[Source](https://openai.com/index/weak-to-strong-generalization)
