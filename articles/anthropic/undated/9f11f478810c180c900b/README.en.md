# A Toy Model of Mechanistic (Un)Faithfulness

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using a toy model computing absolute values, the article shows that a transcoder can learn a computational mechanism different from the original model even when accurately fitting its outputs. Repeated samples in training data and sparsity constraints can induce memorization features absent from the original model, so low reconstruction error does not guarantee mechanistic faithfulness. Preliminary experiments indicate that adding a Jacobian-matching loss can substantially mitigate this unfaithfulness, though the authors also discuss gradient masking and the possibility that feature superposition may make full matching inappropriate.

## Practical use

Provides research reference for evaluating sparse interpretation models: beyond output reconstruction error, one can examine local derivative structure, distinguish whether the true mechanism is recovered from whether the explanation is concise, and test for pseudo-mechanisms introduced by duplicate data.

## Evidence and limitations

The authors explicitly position this as a low-confidence preliminary research note. Evidence comes from simple toy models and does not show the method applies to real large models; the memorization metric is coarse, Jacobian matching can still be circumvented by gradient manipulation, and it is not an established optimal solution.

[Source](https://transformer-circuits.pub/2025/faithfulness-toy-model/index.html)
