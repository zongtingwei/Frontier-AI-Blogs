# Natural Language Autoencoders Produce Unsupervised Explanations of LLM Activations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research proposes the Natural Language Autoencoder (NLA), which uses an activation describer to convert internal activations into text and a reconstructor to reproduce them; after supervised warm-up, reconstruction quality is jointly optimized with reinforcement learning and regression. The authors report that explanation informativeness improves with training, and that in pre-deployment audits of Claude, NLA helped trace language switching, false reports of tool results, and unstated evaluation awareness. On a benchmark of deliberately trained misaligned models, agents equipped with NLA more easily identified root causes, with some runs requiring no access to the target model's training data.

## Practical use

Offers interpretability research a readable hypothesis-generation interface and shows how to cross-validate explanations using training-data checks, attribution graphs, and activation interventions; released code and the open NLA model support reproducibility.

## Evidence and limitations

Explanations can fabricate details, the describer itself is a black box, and it may make inferences beyond what activations contain; results depend on layer position and compute costs are high. Evaluation-awareness metrics lack absolute probability calibration; the no-training-data audits still used target model weights to initialize the NLA, so they cannot be considered free of relevant priors.

[Source](https://transformer-circuits.pub/2026/nla)
