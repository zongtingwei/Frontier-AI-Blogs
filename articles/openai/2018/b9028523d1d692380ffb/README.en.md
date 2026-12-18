# AI Safety via Debate

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-03

The post describes an AI safety technique where two AI agents debate a question and a human judge decides the winner, aiming to provide training signals aligned with human preferences even on complex tasks humans cannot directly supervise. A proof-of-concept experiment on MNIST used a sparse classifier judge that could see only 6 non-black pixels, with two agents alternately revealing pixels and pre-declaring their claimed digit; debate improved the classifier from 59.4% accuracy to an 88.9% win rate for the honest agent on the MNIST test set. OpenAI also released a prototype website for cat-vs-dog image debates where a human plays the judge and debaters.

## Practical use

Introduces a game-theoretic approach to AI alignment that turns supervision into a debate, with a quantified MNIST baseline for comparing later debate-based alignment work; the prototype site lets readers experience debate-based judging firsthand.

## Evidence and limitations

The experiment is an initial proof of concept using an ML classifier rather than a human judge; the authors note the method does not address adversarial examples or distribution shift, self-play has no theoretical optimality guarantee, debate agents cost more compute, and human judges may be insufficiently capable or biased. The cat-dog debate is only a prototype site for human experimentation.

[Source](https://openai.com/index/debate)
