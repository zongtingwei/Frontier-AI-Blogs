---
article_id: 5dc883adf998af62977c
source_content_hash: 4a0e6c7891abaea7a8cca47719158fad4c61cd1c020a1831e255b09d43f2969e
source_summary_hash: 51c38dcc3901f75952ed1d8cffbd141cf4e2e2f79d5b3e986a20505366b2a8d4
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: despite being trained only to predict the next character in the text
  of Amazon reviews.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 627fa4cdc189ab7fe4bc9f34d0e7dadac1a111b09b4b4bfe9f013338c9a71209
---

# Unsupervised Sentiment Neuron

The article introduces an mLSTM trained to predict the next character on 82 million Amazon reviews, whose learned representations contain a single unit highly predictive of sentiment; modifying that unit can also steer the sentiment of generated text. A linear classifier trained on these representations reached 91.8% accuracy on the Stanford Sentiment Treebank, exceeding the previously reported best of 90.2%. The authors also report needing 30 to 100 times fewer labeled examples to match existing supervised systems.

## Practical use

An early case study of how language modeling objectives yield transferable representations, low-label classification, and interpretable internal features.

## Evidence and limitations

Only representation pretraining is unsupervised; the final classifier still uses labeled data. Performance is weaker on long documents and text outside the review domain, and extending to other modalities remains speculative.

[Source](https://openai.com/index/unsupervised-sentiment-neuron)
