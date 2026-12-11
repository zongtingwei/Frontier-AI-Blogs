# Using GPT-4 for Content Moderation

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-15

OpenAI's blog describes using GPT-4 to assist content policy development and moderation decisions: policy experts build a small set of labeled examples, have GPT-4 read the policy and label independently, compare model and human judgments, elicit the model's labeling rationale to clarify policies, and iterate—after which the setup can be deployed as a classifier. GPT-4 can also predict labels to fine-tune smaller models for large-scale data. OpenAI claims this can shrink policy development cycles from months to hours, and says GPT-4's labeling quality is comparable to lightly trained human moderators, though still below experienced, well-trained moderators.

## Practical use

Provides a complete workflow for LLM-based moderation using a platform's own policies, useful for trust and safety teams building AI-assisted moderation; key steps are the policy iteration loop and fine-tuning smaller models.

## Evidence and limitations

The data is self-reported by OpenAI and results depend on its internal experiments. The post acknowledges the model's judgments may carry biases introduced during training and require human-in-the-loop monitoring and verification, and labeling quality does not exceed that of experienced human moderators.

[Source](https://openai.com/index/using-gpt-4-for-content-moderation)
