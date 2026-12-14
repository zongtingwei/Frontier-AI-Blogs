# Mapping the mind of a large language model

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-21

Anthropic used dictionary learning to extract millions of interpretable features from the middle layer of Claude 3.0 Sonnet, covering entities, abstract concepts (such as code bugs, gender bias, and keeping secrets), and safety-related topics (scam emails, sycophancy, power-seeking). The features are multimodal and multilingual, and their proximity in concept space matches human similarity intuitions. Artificially amplifying or suppressing features correspondingly changes model outputs—for example, forcing activation of the scam email feature bypasses harmlessness training to generate scam emails—indicating a causal link between features and model behavior.

## Practical use

Shows the practical methods and findings of mechanistic interpretability on a production-grade large model, useful for understanding feature-level safety monitoring, debiasing, or steering approaches, as well as the method's cost and limits.

## Evidence and limitations

The extracted features represent only a small fraction of the model's learned concepts, and full extraction would cost more compute than training the model itself. The study identifies existing capabilities rather than new ones, and the blog itself notes the safety improvements remain hypothetical—no evidence that safety-related features can actually improve safety.

[Source](https://www.anthropic.com/research/mapping-mind-language-model)
