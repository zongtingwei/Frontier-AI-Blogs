# Engineering Monosemanticity in Toy Models

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/86e3d0ea5d38a828999c97c7efb6e07f5ca1fd07a7725ee8a9279fa9eb4c3543.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-11-16

A technical report by Adam S. Jermyn, Nicholas Schiefer, and Evan Hubinger explores actively engineering monosemanticity in toy models using a two-layer architecture (linear layer with bias, nonlinearity, linear output) whose nonlinearity dimension k can be set independently of input dimension d and feature count N, tested on three tasks (feature decoder, random reprojector, absolute value calculator) with N=512, d=64, sparse and unevenly frequent features (uniform and power-law). Key findings: sparse features allow training to find local minima with nearly identical loss but very different monosemanticity; more monosemantic minima have moderately negative neuron biases while polysemantic ones have positive biases, so negative initial bias plus slow weight decay applied only to biases robustly guides training into highly monosemantic minima, matching L1 regularization in effectiveness; more neurons per layer increases monosemanticity at higher compute cost, while naive sparsification significantly hurts performance; findings hold for ReLU and GeLU activations and both frequency distributions, with unclear results for SoLU. Mechanistic analysis finds single monosemantic neurons denoise interference and output feature magnitude estimates, pairs of them distinguish real features from interference, and remaining polysemantic neurons implement an approximately identity-like low-rank linear map for adjusting output confidence.

## Practical use

Gives interpretability researchers a concrete training recipe (negative initial bias plus bias-only slow weight decay) with its applicability conditions, quantitative monosemanticity metrics, and a mechanistic account of the division of labor between monosemantic and polysemantic neurons, useful for designing follow-up sparse autoencoder or feature engineering experiments.

## Evidence and limitations

All conclusions rest on synthetic toy models (N=512, d=64) and three specific tasks, untested on real language models or real data; the negative-bias method is sensitive to the weight decay rate (the absolute value task needs higher learning rate or lower decay rate), SoLU experiments were inconclusive, and the algorithm of the most polysemantic model remains unexplained—mechanistic interpretation covers only monosemantic-limit models on the feature decoder task.

[Source](https://arxiv.org/pdf/2211.09169)
