# Introducing gpt-oss-safeguard

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-29

OpenAI has released gpt-oss-safeguard as a research preview, in 120b and 20b sizes—safety-classification fine-tunes of the gpt-oss open-weight models under the Apache 2.0 license, downloadable from Hugging Face. The models read developer-provided policy text directly at inference time to classify messages, completions, and full conversations, outputting conclusions with chain-of-thought reasoning, so policies can be iterated without retraining. OpenAI reports that multi-policy accuracy exceeds gpt-5-thinking and the gpt-oss base models, slightly outperforming all tested models on a 2022 moderation dataset, while performing slightly below its internal Safety Reasoner and gpt-5-thinking on ToxicChat.

## Practical use

Useful for safety scenarios requiring classification under custom policies, such as detecting cheating discussions in game forums or screening suspected fake reviews on e-commerce platforms—especially when risks evolve quickly, domains are nuanced, labeled samples are scarce, and explainability matters more than latency. Developers can download the models and consult the official technical report on safety performance.

## Evidence and limitations

Traditional classifiers trained on large amounts of high-quality labeled samples can still outperform the model's direct inference on some tasks; its time and compute costs are high, making full-content coverage difficult, so OpenAI suggests pre-screening with small fast classifiers or calling asynchronously. Results are company-reported, with some comparisons to gpt-oss-safeguard not reaching statistical significance, and this is a research preview that OpenAI says it will iterate on based on community feedback.

[Source](https://openai.com/index/introducing-gpt-oss-safeguard)
