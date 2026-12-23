# Finding GPT-4's mistakes with GPT-4

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-27

The blog introduces CriticGPT, a GPT-4-based model trained to write critiques of ChatGPT's code outputs, helping RLHF human trainers spot errors. Trainers manually inserted bugs into ChatGPT code and wrote demonstration critiques, which were used to train the model with RLHF. In experiments, critiques written by humans with CriticGPT were preferred by a second trainer over 60% of the time, and on naturally occurring errors, CriticGPT's critiques beat ChatGPT's critiques in 63% of cases.

## Practical use

It shows how critique models can assist humans in reviewing AI outputs, with a reusable data-construction approach (manually inserted errors plus written demonstration critiques) and test-time search to tune the precision-recall tradeoff between hallucinations and error detection, useful for designing RLHF labeling aids.

## Evidence and limitations

The model was trained only on ChatGPT's shorter responses at the time and does not yet cover long, complex tasks; CriticGPT still hallucinates errors, which can cause trainer mislabeling. The work focuses on errors identifiable at a single point, not those spread across multiple locations, and extremely complex tasks may remain beyond correct evaluation even for model-assisted experts.

[Source](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)
