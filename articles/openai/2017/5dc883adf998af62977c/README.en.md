# Unsupervised Sentiment Neuron

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-06

The article introduces an mLSTM trained to predict the next character on 82 million Amazon reviews, whose learned representations contain a single unit highly predictive of sentiment; modifying that unit can also steer the sentiment of generated text. A linear classifier trained on these representations reached 91.8% accuracy on the Stanford Sentiment Treebank, exceeding the previously reported best of 90.2%. The authors also report needing 30 to 100 times fewer labeled examples to match existing supervised systems.

## Practical use

An early case study of how language modeling objectives yield transferable representations, low-label classification, and interpretable internal features.

## Evidence and limitations

Only representation pretraining is unsupervised; the final classifier still uses labeled data. Performance is weaker on long documents and text outside the review domain, and extending to other modalities remains speculative.

[Source](https://openai.com/index/unsupervised-sentiment-neuron)
