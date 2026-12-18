# How JetBrains Built AI Assistant on the OpenAI API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-21

This blog describes how JetBrains integrated the OpenAI API into its IDE products (such as PyCharm and IntelliJ IDEA) as AI Assistant. After comparing several LLM providers, JetBrains chose OpenAI based on advanced reasoning capabilities, technical support, and performance on metrics like latency, accuracy, and throughput. According to a survey at the time, 77% of developers felt more productive, 71% completed tasks faster, and 78% reduced time spent finding information; AI Assistant became the fastest-growing product in the company's 24-year history.

## Practical use

Shows JetBrains' evaluation criteria for choosing an LLM provider (reasoning ability, support, performance metrics) and AI Assistant's concrete features—generating tests and variable names, writing business logic in natural language, generating documentation and commit messages, explaining and refactoring code, and explaining errors with suggested fixes—useful as a reference for designing IDE AI features.

## Evidence and limitations

The content comes from an official OpenAI customer case study, and the productivity figures are JetBrains' self-reported survey results with no stated sample size or control methodology, so they do not represent objective performance benchmarks. The newly mentioned features (project structure generation, terminal workflow automation) were prototypes at the time, reflecting planned direction only.

[Source](https://openai.com/index/jetbrains)
