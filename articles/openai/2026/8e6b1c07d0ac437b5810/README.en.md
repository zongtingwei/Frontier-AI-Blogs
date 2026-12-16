# How Mazda and OpenAI are rethinking automotive design with Astra

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

OpenAI and Mazda used Astra to autonomously design a crash energy-absorbing box (in simulation, absorbing nearly twice as much energy as a rectangular blank with unchanged peak force) and to optimize a front fascia panel (dozens of designs tested in 24 hours; local pressure losses reduced 12.8%, though overall vehicle drag worsened). They then ran four groups of four agents in parallel to optimize a 2017 Mazda CX-5, with long OpenFOAM simulations estimating a 9.3% reduction in vehicle drag. Astra built a surrogate model on the DrivAerML dataset, cutting drag prediction error from 5.7% zero-shot to 0.95%, and used the surrogate to explore over 1,200 designs in four hours, predicting an 8% drag reduction.

## Practical use

Shows concrete workflows for AI agents in crash-safety and aerodynamic simulation optimization (Codex skills, Siemens NX, HyperMesh, OpenFOAM), multi-agent collaboration patterns, and surrogate-model-accelerated design exploration with error figures.

## Evidence and limitations

Main results are simulation-based: for example, the fascia improvement increased rear drag in higher-fidelity full-vehicle STAR-CCM+ simulations; surrogate-based optimization risks exploiting model error; no physical wind-tunnel or real-world validation is reported. Crash energy absorption and internal benchmark scores are company-reported results.

[Source](https://openai.com/index/mazda-openai-automotive-design-astra)
