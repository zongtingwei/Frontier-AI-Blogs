# Google analyzes how models, hardware and energy choices can reduce AI training emissions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-04-22

The blog introduces Google’s analysis of the energy and carbon costs of training six machine learning models, five of them its own. Google reports that emissions from developing Evolved Transformer were nearly 100 times lower than a widely cited estimate, while sparse activation in GShard and Switch Transformer reduced energy use to less than one tenth of that expected for similarly sized dense models without sacrificing accuracy. The article argues that combining appropriate models, processors, data centers and energy sources can reduce training’s carbon footprint by a factor of 1,000.

## Practical use

The article provides four dimensions to evaluate when planning training resources and emphasizes reducing electricity consumption first, then considering the carbon intensity of the local grid and energy supply.

## Evidence and limitations

This is Google’s analysis of selected models and infrastructure; the thousandfold reduction depends on the combination of conditions and comparison baseline and is not a measured benefit available to every training task. The analysis focuses on training and cannot establish emissions from all AI use or the complete lifecycle.

[Source](https://blog.google/innovation-and-ai/technology/ai/minimizing-carbon-footprint)
