# Measuring the persuasiveness of language models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-09

Anthropic ran a three-step experiment: participants rated a claim, read a roughly 250-word argument, then re-rated, with the shift in stance serving as the persuasiveness measure. The study covered 28 relatively non-polarized topics and 56 claims, comparing compact and frontier models across the Claude 1/2/3 generations, with 3,832 participants writing or scoring arguments. Persuasiveness rose with each successive model generation, Claude 3 Opus's arguments showed no statistically significant difference from those written by human writers, and control conditions (arguing against indisputable factual claims) scored near zero.

## Practical use

Provides a reusable persuasiveness measurement method and a public dataset (Hugging Face), useful for studying AI persuasiveness evaluation, the relationship between model scale and capability, and misinformation risk. The study also found that the Deceptive prompting strategy, which permits fabricating facts, was the most persuasive overall, suggesting people often fail to verify information.

## Evidence and limitations

The experiment tested only single-turn arguments, was conducted mainly in English and a US cultural context, the human writers were not professional persuasion experts, and no post-experiment behavioral change was measured. Persuasiveness relied on self-reported stance shifts, potentially affected by anchoring effects and participant expectations, so results may not generalize to real-world settings or other languages and cultures.

[Source](https://www.anthropic.com/research/measuring-model-persuasiveness)
