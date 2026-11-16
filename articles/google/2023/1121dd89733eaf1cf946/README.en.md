# FunSearch Uses Large Language Models to Search for Mathematical Discoveries and Algorithms

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-14

FunSearch combines a pretrained LLM that generates code with an automated evaluator in an evolutionary loop, retaining high-scoring, concise, interpretable programs while guarding against hallucinations. In some cap set settings it found the largest sets known at the time, described in the blog as the largest increase in 20 years; for online bin packing, its tailored heuristics used fewer bins than established methods. A December 2024 arXiv report also explored humans writing a solution backbone while an LLM evolved its steering function, and mentioned Gemini 1.5 Flash and Bayesian optimization applications.

## Practical use

It is applicable to mathematical and combinatorial problems with automatic scoring and a need for inspectable programs, and offers a concrete human–AI division of labor for developing heuristics.

## Evidence and limitations

The results concern the problems and settings reported in the blog, while industrial deployment benefits remain prospective. The competitive-programming update is an arXiv report, and approximate-solver performance cannot be generalized to guaranteed discoveries across science and engineering.

[Source](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models)
