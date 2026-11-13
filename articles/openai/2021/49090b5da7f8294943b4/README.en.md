# Improving language model behavior by training on a curated dataset

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-06-10

The article describes fine-tuning GPT-3 models of various sizes on 80 question-answer samples written around specific value orientations, comparing against base models and control models fine-tuned on similar-sized data. OpenAI reported that human evaluation showed significantly improved adherence to target behaviors, with larger models benefiting more, and no degradation on tested downstream tasks. The study stresses that ideal behavior depends on application and social context, and setting value standards requires participation from different groups.

## Practical use

Offers a reference for small-sample behavior fine-tuning: define behavior categories, write examples, and iterate the dataset with human evaluation, toxicity scoring, and group-association analysis.

## Evidence and limitations

The experiments used English question answering and limited prompts; robustness across languages, other generation modalities, and real prompt distributions is unclear. The value categories are not exhaustive, and toxicity scoring may itself carry bias.

[Source](https://openai.com/index/improving-language-model-behavior)
