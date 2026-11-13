# Zendesk uses OpenAI to build adaptive service agents focused on resolutions

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-27

The article describes Zendesk's then-piloting customer service agents, which assign task identification, multi-turn RAG, process compilation, and execution to different agents, with natural-language business rules constraining actions. The company claims this setup shortens configuration time from days to minutes, and combines offline evaluation with online resolution rate, edit rate, and latency when choosing models. The platform targets an 80% automation rate, but broader pilot metrics have not yet been published.

## Practical use

It offers an architectural reference for customer service systems moving from intent classification toward multi-turn reasoning with controlled execution, and shows how model selection, launch previews, and continuous evaluation can be combined.

## Evidence and limitations

The efficiency improvements are company-reported, and the 80% figure is a goal rather than a validated general outcome; pilot scale and evaluation methods are not detailed, and displayed chains of thought alone do not prove that decision explanations are faithful or reliable.

[Source](https://openai.com/index/zendesk)
