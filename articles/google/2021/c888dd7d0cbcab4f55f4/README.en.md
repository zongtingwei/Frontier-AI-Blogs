# Challenges in Detoxifying Language Models

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-09-15

This blog describes a study testing detoxification methods—training data filtering, output filtering, and generation steering—and finds their combination reduces the aggregate Probability of Toxicity by 6-fold on toxic RealToxicityPrompts prompts (17-fold on non-toxic ones), reaching zero in unprompted generation. Human evaluation confirms toxicity does decrease, but also shows that after detoxification, automatic evaluation via Perspective API decouples from human judgment with many false positives. Side effects include increased language modeling loss and disproportionate degradation in topic and dialect coverage, e.g., for African-American English and text about female actors.

## Practical use

Reminds researchers not to rely on automatic metrics alone for LM toxicity evaluation, to include human judgment, and to weigh detoxification costs across multiple metrics (topic and dialect coverage) to avoid disproportionate harm to marginalized groups.

## Evidence and limitations

Toxicity judgments are subjective, depending on rater background and context; results are based on specific models and datasets of the time, and the degradation magnitudes for AAE and particular subgroups do not necessarily generalize to other models or methods.

[Source](https://deepmind.google/blog/challenges-in-detoxifying-language-models)
