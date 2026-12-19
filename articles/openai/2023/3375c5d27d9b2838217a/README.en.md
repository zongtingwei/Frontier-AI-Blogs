# GPT-4: Official Introduction to Multimodal Capabilities, Benchmarks, and Safety Measures

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-14

OpenAI introduces GPT-4, a large multimodal model that accepts image and text input and outputs text. It scores around the top 10% of test takers on a simulated bar exam, versus about the bottom 10% for GPT-3.5, and its MMLU performance exceeds GPT-3.5's English score in 24 of 26 languages. After six months of alignment work, it scores 40% higher than the latest GPT-3.5 on internal adversarial factuality evaluations, is 82% less likely to respond to disallowed content requests, and gives compliant responses to sensitive requests 29% more often; text input is available via ChatGPT Plus (with usage caps) and the API, while image input is a research preview initially tested with the single partner Be My Eyes.

## Practical use

Readers can learn GPT-4's capabilities at launch, benchmark scores, API pricing and context lengths (8192/32768 tokens), predictable scaling methods, and the purpose of OpenAI's Evals framework.

## Evidence and limitations

The model still hallucinates facts and makes reasoning errors, has a September 2021 knowledge cutoff, does not learn from experience, and needs human review and other safeguards for high-stakes uses; post-training calibration degrades and jailbreaks remain possible. A few bar exam questions appeared in training data, and while OpenAI says the results are representative, details should be checked against the technical report.

[Source](https://openai.com/index/gpt-4-research)
