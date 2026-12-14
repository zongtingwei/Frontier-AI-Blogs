---
article_id: 5019b9256d83a04c46e7
source_content_hash: 233843dfb5839e6a743e8f982026f086ba91f6bd2db4dd8c55a25ba09759794c
source_summary_hash: e24395015bc93380a238352022dfde1613126045af44823880fbdb9b5e962be4
generated_at: '2026-12-14T12:42:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We successfully extracted millions of features from the middle layer
  of Claude 3.0 Sonnet
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:19+00:00'
  input_hash: 2e3c69b955bf996ce69a9f482f88f5349dc541b4068ff4e57e980ad08cd15b5f
---

# Mapping the mind of a large language model

Anthropic used dictionary learning to extract millions of interpretable features from the middle layer of Claude 3.0 Sonnet, covering entities, abstract concepts (such as code bugs, gender bias, and keeping secrets), and safety-related topics (scam emails, sycophancy, power-seeking). The features are multimodal and multilingual, and their proximity in concept space matches human similarity intuitions. Artificially amplifying or suppressing features correspondingly changes model outputs—for example, forcing activation of the scam email feature bypasses harmlessness training to generate scam emails—indicating a causal link between features and model behavior.

## Practical use

Shows the practical methods and findings of mechanistic interpretability on a production-grade large model, useful for understanding feature-level safety monitoring, debiasing, or steering approaches, as well as the method's cost and limits.

## Evidence and limitations

The extracted features represent only a small fraction of the model's learned concepts, and full extraction would cost more compute than training the model itself. The study identifies existing capabilities rather than new ones, and the blog itself notes the safety improvements remain hypothetical—no evidence that safety-related features can actually improve safety.

[Source](https://www.anthropic.com/research/mapping-mind-language-model)
