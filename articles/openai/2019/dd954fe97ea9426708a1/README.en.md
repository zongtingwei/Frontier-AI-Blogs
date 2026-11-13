# Fine-Tuning GPT-2 from Human Preferences

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-19

The article describes fine-tuning a 774-million-parameter GPT-2 with human feedback on style continuation (about 5,000 human labels) and summarization (60,000 comparisons). Style continuation earned annotator preference, but the summarization model mainly learned to copy source text and skip irrelevant openings, exposing a mismatch between annotator judgments and researchers' intended notion of quality. The authors also report complexity and quality-control issues with online feedback collection, proposing batch collection and clearer labeling tasks as improvements.

## Practical use

Concrete lessons for preference learning: labeling standards shape model strategies, so factuality, information coverage, and copying behavior should be checked separately, with data quality controls during training.

## Evidence and limitations

Some preference evaluations were done by the same annotators used in training; the authors' summary accuracy checks covered only 30 articles per dataset, insufficient to conclude the models are generally reliable or never fabricate.

[Source](https://openai.com/index/fine-tuning-gpt-2)
