---
article_id: 5dc883adf998af62977c
source_content_hash: dafa88f5e6d16a2ef96de6789656c15b402801e8b2d36d4b0902912266ff66e1
source_summary_hash: b777cc2ac3a05370d92e0cf2de99e03693361e28b3a06495dfb65a0b753a5edb
generated_at: '2026-12-19T06:35:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained only to predict the next character in the text of Amazon reviews
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:19+00:00'
  input_hash: 6047a92dd339b257e7e3fc31765b486610b87bd6b3075020e4f23b44f7f6e716
---

# Unsupervised Sentiment Neutron: Learning Sentiment Representations by Predicting the Next Character

OpenAI trained a 4096-unit multiplicative LSTM on 82 million Amazon reviews with the sole objective of predicting the next character. A linear model on its units reached 91.8% accuracy on the Stanford Sentiment Treebank (previous best 90.2%), and an L1-regularized model matched a multi-channel CNN with just 11 labeled examples and CT-LSTM Ensembles with 232. Training also produced a single 'sentiment neuron' that carries nearly all the sentiment signal, and changing its value directly controls the sentiment of generated text.

## Practical use

Shows how large next-step prediction models can learn high-quality unsupervised representations, and gives concrete methods and data-efficiency comparisons for sentiment classification with pretrained representations plus linear models when labeled data is scarce.

## Evidence and limitations

Results come from a character-level model trained on Amazon reviews; the blog itself notes weaker performance on long-document datasets and degradation when input text deviates from review-style data. Long-text memory and broader-domain applicability remain unverified, and suggestions such as video prediction models are speculative rather than validated.

[Source](https://openai.com/index/unsupervised-sentiment-neuron)
