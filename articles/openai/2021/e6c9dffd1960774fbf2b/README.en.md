# Customizing GPT-3 for Your Application

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-14

The article introduces the then-available GPT-3 fine-tuning feature, letting developers train custom models on their own data and lower runtime cost and latency with shorter prompts. Using examples of tax transaction classification, customer feedback summarization, learning content generation, and paper conclusion extraction, OpenAI reports quality improvements, including Viable raising feedback-summarization accuracy from 66% to 90%; the article also describes iterating by continuously feeding in user feedback data.

## Practical use

It provides a historical case for comparing prompt design with fine-tuning and a reference for building pipelines around business samples, ongoing feedback, and task-level quality evaluation.

## Evidence and limitations

The corporate accuracy figures lack a common evaluation protocol, so they cannot be directly compared or guaranteed to replicate; the tax and research-assistance cases do not prove domain conclusions are always reliable, and the API description reflects the state at the time.

[Source](https://openai.com/index/customizing-gpt-3)
