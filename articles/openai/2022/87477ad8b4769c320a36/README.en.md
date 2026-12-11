# InstructGPT: aligning language models to follow instructions with RLHF

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-01-27

OpenAI trained InstructGPT using RLHF: collecting human demonstrations and output rankings, training a reward model, then fine-tuning GPT-3 with PPO. The 1.3B-parameter InstructGPT produced outputs preferred over those of 175B GPT-3 by labelers, while reducing fabricated facts and toxic outputs, and it became the default API model. The authors mixed some pretraining data into fine-tuning to reduce the 'alignment tax.'

## Practical use

Useful for understanding the concrete three-step RLHF pipeline (demonstrations, reward model, PPO fine-tuning) and practical methods for evaluating alignment via human preference and mitigating the alignment tax.

## Evidence and limitations

Evaluations rely mainly on OpenAI's own labelers' preferences plus public benchmarks like TruthfulQA and RealToxicityPrompts; the blog admits the model still generates toxic, biased, or fabricated content, alignment reflects labeler and team preferences rather than broader populations, and non-English settings were untested.

[Source](https://openai.com/index/instruction-following)
