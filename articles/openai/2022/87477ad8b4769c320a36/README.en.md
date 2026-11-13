# Aligning language models to follow instructions

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-01-27

The article introduces InstructGPT: supervised fine-tuning on human demonstrations, then training a reward model on ranked outputs, then optimizing the policy with PPO. OpenAI reports that in API-prompt evaluations labelers preferred the 1.3B-parameter InstructGPT over the 175B-parameter GPT-3, with the former fabricating facts less often and showing slightly lower toxicity; mixing pretraining data during training mitigated some performance losses on academic tasks, and these models were then the API's default language models.

## Practical use

Systematically demonstrates the training pipeline from demonstration data and preference comparisons to reinforcement learning, and offers concrete approaches to mitigating capability loss from alignment training.

## Evidence and limitations

Preference results are shaped by labelers, customer prompts, and English-language cultural background, and do not represent broad population consensus; the models still produce incorrect or harmful content and may be easier to misuse because they follow instructions better.

[Source](https://openai.com/index/instruction-following)
