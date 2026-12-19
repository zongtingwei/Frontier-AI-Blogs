# Unsupervised Sentiment Neutron: Learning Sentiment Representations by Predicting the Next Character

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-06

OpenAI trained a 4096-unit multiplicative LSTM on 82 million Amazon reviews with the sole objective of predicting the next character. A linear model on its units reached 91.8% accuracy on the Stanford Sentiment Treebank (previous best 90.2%), and an L1-regularized model matched a multi-channel CNN with just 11 labeled examples and CT-LSTM Ensembles with 232. Training also produced a single 'sentiment neuron' that carries nearly all the sentiment signal, and changing its value directly controls the sentiment of generated text.

## Practical use

Shows how large next-step prediction models can learn high-quality unsupervised representations, and gives concrete methods and data-efficiency comparisons for sentiment classification with pretrained representations plus linear models when labeled data is scarce.

## Evidence and limitations

Results come from a character-level model trained on Amazon reviews; the blog itself notes weaker performance on long-document datasets and degradation when input text deviates from review-style data. Long-text memory and broader-domain applicability remain unverified, and suggestions such as video prediction models are speculative rather than validated.

[Source](https://openai.com/index/unsupervised-sentiment-neuron)
