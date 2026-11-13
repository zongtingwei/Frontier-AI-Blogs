# Solving (some) formal math olympiad problems

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-02

The article describes a neural theorem prover for Lean that uses language models to generate proof steps and adds newly discovered proofs to training data. Its 'statement curriculum learning' involves manually collecting problems of varying difficulty without attached proofs; after eight search-and-retrain rounds, OpenAI reports miniF2F performance improved from the previous best of 29.3% to 41.2%, plus solving some AMC12 and AIME problems and two problems adapted from IMO problems.

## Practical use

Offers a methodological reference for automatic reasoning research combining formal-system verification, language-model search, and difficulty-stratified training data.

## Evidence and limitations

The results apply to formalized statements and specified benchmarks, not automatic understanding and solving of arbitrary natural-language competition problems; the authors state they only occasionally solve the hardest problems, far below the level of strong human competitors.

[Source](https://openai.com/index/formal-math)
