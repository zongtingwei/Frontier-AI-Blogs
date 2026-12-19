# How Many Neurons Does a Model Use to Store Someone's Birth Year?

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The blog studies how birth years are stored in Nemotron 3 Ultra, a 550B-parameter mixture-of-experts model, which correctly completes the birth year of 768,474 people (out of 1.8 million Wikipedia individuals, restricted to those born within the millennium; correctness means the joint probability of the last three digits exceeds 50%). Results show that years of famous people can be stored in layers L34-42 by few or even single highly interpretable neurons (for the most famous people, after ablating tens of thousands of active neurons, adding back a single neuron restored about 80% of the damage in roughly half of cases), while years of obscure people are distributed across the outputs of dozens to hundreds of neurons that jointly focus on the correct year through constructive interference, with no single neuron interpretable or necessary. The authors hypothesize the model uses surface features like nationality and name spelling to hash each person onto different neurons in multiple ways, storing more facts with limited neurons; this pattern also appears in other tested models.

## Practical use

Helps understand how distributed information storage coexists with single-neuron interpretability in large models: it offers a behavior-driven method for finding neurons in interpretability research and cautions against inferring from a few clean-neuron examples that most model information is localized and interpretable; facts about obscure people cannot be reasoned about from neuron text descriptions alone.

## Evidence and limitations

Conclusions are based on birth years as a specific fact type, on the tested models, and on people born within the millennium who have Wikipedia pages; 'correct completion' is defined as joint probability of the last three digits exceeding 50%. Single-neuron recovery examples are anecdotal, with the authors explicitly warning against over-relying on a single enticing example, and the explanatory mechanism (such as the hashing hypothesis) remains speculative and not fully verified.

[Source](https://transformer-circuits.pub/2026/birthyears/index.html)
