# Aligning language models to follow instructions

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-01-27

OpenAI describes InstructGPT: using prompts submitted by API users, labelers first write demonstrations for supervised fine-tuning, then rank model outputs to train a reward model, and finally fine-tune GPT-3 with PPO using the reward model as the signal. Results show labelers prefer 1.3B InstructGPT outputs over 175B GPT-3, the model fabricates facts less and is slightly less toxic, and performance on academic NLP benchmarks was preserved by mixing in pretraining data. These models were deployed at the time as the default language models on the API.

## Practical use

Explains the concrete three-step RLHF process (demonstration collection, reward model training, PPO fine-tuning) and the method of mitigating the alignment tax (mixing original pretraining data into likelihood training), useful for studying human-feedback alignment.

## Evidence and limitations

The blog itself states the models still generate toxic, biased, and sexual violence content and fabricate facts; they were trained only on English instructions and skew toward English-speaking cultural values. The models may also be more easily misused to produce unsafe outputs, reliable instruction refusal remains an open problem, performance on broader user preferences and disagreement among human raters needs further study, and some toxicity metrics (e.g., rates of pornographic/violent content) showed no significant improvement over GPT-3.

[Source](https://openai.com/index/instruction-following)
