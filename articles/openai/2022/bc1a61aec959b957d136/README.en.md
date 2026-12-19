# Introducing ChatGPT

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-11-30

This post introduces ChatGPT, a model that interacts in a conversational format and is a sister model to InstructGPT. It can answer follow-up questions, admit mistakes, challenge incorrect premises, and refuse inappropriate requests. Training used RLHF: human trainers wrote both sides of dialogues for supervised fine-tuning, ranked model response quality to train a reward model, and iterated with Proximal Policy Optimization; the model is built on the GPT-3.5 series and completed training in early 2022. Officially acknowledged limitations include generating plausible but incorrect answers, sensitivity to input phrasing, verbose responses, guessing on ambiguous questions rather than asking for clarification, sometimes responding to harmful instructions or exhibiting bias, and use of the Moderation API to warn or block unsafe content.

## Practical use

Useful for understanding ChatGPT's positioning at launch, its three-step training pipeline (supervised fine-tuning, reward model, PPO), and the official limitations list given at release.

## Evidence and limitations

It is an official introduction from the 2022 research preview stage, and the model has since evolved substantially. The limitations are self-reported by the company, with no quantitative evaluation data provided.

[Source](https://openai.com/index/chatgpt)
