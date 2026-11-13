# A small number of samples can poison LLMs of any size

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-09

Anthropic and collaborators studied pretraining data poisoning on models from 600M to 13B parameters, using fixed trigger words to induce gibberish outputs and varying amounts of clean data and malicious documents. Across 72 trained models, the study reports that 250 malicious documents sufficed to implant a backdoor in this setting, while 100 were not enough to reliably succeed. The findings suggest poisoning effectiveness depends more on the absolute number of malicious samples than their proportion in the training set.

## Practical use

Signals that security research and data governance should attend to small numbers of malicious samples; risk cannot be judged as reduced merely because training corpora grow or contamination ratios fall.

## Evidence and limitations

Evidence is limited to models up to 13B parameters and a simple gibberish backdoor, measured via output perplexity; generalization to larger models, complex harmful behaviors, or post-trained systems remains unclear.

[Source](https://www.anthropic.com/research/small-samples-poison)
