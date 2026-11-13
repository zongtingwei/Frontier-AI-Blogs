# New and improved content moderation tooling

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-08-10

The article introduces the Moderation endpoint, which uses GPT-based classifiers to judge whether text is sexual, hateful, violent, or promotes self-harm, helping developers supplement human oversight and reduce application misuse. OpenAI also released a methodology paper and a labeled Common Crawl evaluation dataset covering the relevant categories, with the virtual-character service Inworld as an example use case. At the time, free moderation covered content generated via the OpenAI API and did not support monitoring third-party traffic.

## Practical use

Useful for understanding how to access text moderation through a unified API, and as an entry point for moderation methodology research and evaluation data.

## Evidence and limitations

The article gives no accuracy, latency, or misclassification figures; claims of being faster and more accurate are official descriptions only. Classifier-based moderation does not guarantee elimination of all inappropriate content, and the free scope was policy at that time.

[Source](https://openai.com/index/new-and-improved-content-moderation-tooling)
