# DALL·E 2 pre-training mitigations

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-28

The article describes three data-level measures: filtering violent and sexual images, reweighting to mitigate bias introduced by filtering, and removing near-duplicate images to reduce training-image reproduction. GLIDE control experiments showed filtering reduced explicit content but could worsen gender bias; reweighting improved related proxy metrics. Deduplication removed nearly a quarter of the data, human evaluation slightly improved, and the model showed no reproduction in nearest-neighbor checks over 50,000 training prompts and their generated images.

## Practical use

Offers concrete methods for data governance in large-scale generative models and shows the interplay between safety filtering, distribution shift, and memorization that must be evaluated together.

## Evidence and limitations

Keyword frequency is only a bias proxy metric, and reweighting does not equal eliminating underlying bias; no reproduction found in limited testing does not guarantee memorization is fully eliminated, and filtering also removed many legitimate images.

[Source](https://openai.com/index/dall-e-2-pre-training-mitigations)
