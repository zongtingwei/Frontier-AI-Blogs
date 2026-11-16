# Gopher, Language-Model Risk Taxonomy, and the RETRO Retrieval Architecture

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-08

The blog introduces three studies. In a model series ranging from 44 million to 280 billion parameters, the largest model, Gopher, improved substantially on reading comprehension, fact-checking, and MMLU, but scale offered limited gains in logical reasoning and common-sense tasks; repetition, stereotypical bias, and confident misinformation persisted. A second paper classified ethical and social risks into six themes and detailed 21 risks. The third introduced RETRO, which uses Internet-scale retrieval during pretraining, matches a regular Transformer with an order of magnitude fewer parameters, and makes relied-upon corpus passages easier to trace.

## Practical use

The work supports comparisons of scaling benefits, documentation of failure modes, planning of risk evaluation and mitigation, and assessment of retrieval-enhanced architectures for training efficiency and output interpretability.

## Evidence and limitations

Performance and efficiency claims come from the reported papers and benchmarks, not evidence of safe or reliable deployment. The authors state that existing benchmarks cannot adequately assess some risks, and coherent dialogue coexists with persistent misinformation and bias failures.

[Source](https://deepmind.google/blog/language-modelling-at-scale-gopher-ethical-considerations-and-retrieval)
