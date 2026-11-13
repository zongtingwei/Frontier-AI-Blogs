# Evaluating large language models trained on code

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-07

The research introduces Codex, fine-tuned on public GitHub code, and releases HumanEval, which evaluates functional correctness by generating programs from docstrings. OpenAI reported a solve rate of 28.8% versus 0% for GPT-3 and 11.4% for GPT-J, with 70.2% of problems having a correct solution among 100 samples per problem, while noting the model still struggles with long operation chains and binding operations to variables.

## Practical use

Provides a functional-test benchmark for code generation evaluation and shows that repeated sampling widens correct-solution coverage, useful for comparing performance under different inference budgets.

## Evidence and limitations

Coverage under 100 samples is not the same as single-attempt success rate and does not show the system can automatically select correct answers. Evaluation focuses on Python, and the research model differs from the production version supporting Copilot at the time.

[Source](https://openai.com/index/evaluating-large-language-models-trained-on-code)
