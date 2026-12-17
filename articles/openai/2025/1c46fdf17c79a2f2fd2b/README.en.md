# gpt-oss-120b & gpt-oss-20b Model Card

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-05

The model card introduces gpt-oss-120b and gpt-oss-20b, open-weight text-only reasoning models released under the Apache 2.0 license. They are compatible with the Responses API and support tool calling (web search, Python code execution), full chain of thought, Structured Outputs, and adjustable reasoning effort. Because attackers can fine-tune open models to bypass safety restrictions, developers must add their own system-level safeguards. OpenAI ran Preparedness Framework capability evaluations on gpt-oss-120b, finding that the default model does not reach the indicative thresholds for High capability in the biochemistry, cyberattack, and AI self-improvement tracking categories; adversarial fine-tuning tests, reviewed by the Safety Advisory Group (SAG), also did not reveal high-risk capabilities, and its post-fine-tuning performance was comparable to existing open models.

## Practical use

Helps developers understand the models' intended uses, customization capabilities, safety risk profile, and official capability evaluation results, so they can decide whether and how to deploy them in local systems or agentic workflows, while clarifying that security protections beyond the model are their own responsibility.

## Evidence and limitations

The capability conclusions are OpenAI self-reported results covering three Preparedness Framework tracking categories and two supplementary questions. The model card does not represent the safety of any specific deployed system; each user must decide on and implement their own safety measures.

[Source](https://openai.com/index/gpt-oss-model-card)
