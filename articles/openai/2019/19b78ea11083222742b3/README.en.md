# Deep double descent

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-12-05

The blog describes the double descent phenomenon observed in CNNs, ResNets, and transformers: as model size, data amount, or training time increases, test error first falls, then rises, then falls again, with the peak occurring in the critical regime where the model just barely fits the training set. It presents three cases: model-wise double descent, sample non-monotonicity (at some intermediate model size, increasing training data to 4.5x actually hurts test performance), and epoch-wise double descent where training longer can reverse overfitting. Label noise amplifies the phenomenon, and SGD's implicit biases are thought to explain why well-performing models emerge in the overparameterized regime.

## Practical use

It helps explain why both 'bigger models are worse' and 'bigger models are better' are incomplete; when training large models, one can watch for test error peaks near the interpolation threshold, avoid letting early stopping or regularization mask the phenomenon, and explain cases where more data hurts.

## Evidence and limitations

The blog is an OpenAI research report consisting of experimental observations and preliminary intuitions; the authors state the mechanism is not fully understood and list it as an important open problem. The phenomenon is most pronounced without early stopping or regularization, and the sample non-monotonicity result is based on transformer experiments on a language translation task, not a universal conclusion.

[Source](https://openai.com/index/deep-double-descent)
