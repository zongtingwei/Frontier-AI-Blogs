# Solving (some) formal math olympiad problems

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-02

This post describes OpenAI's neural theorem prover for Lean, which uses statement curriculum learning: manually collecting statements of varying difficulty (without requiring existing proofs), iteratively searching for new proofs and retraining the model over 8 iterations. The prover set a new miniF2F benchmark record of 41.2% (previous 29.3%) and closes some AMC12 and AIME problems plus 2 problems adapted from the IMO.

## Practical use

Useful for understanding how language-model sampling policies handle the unbounded action space of formal mathematics and how auxiliary-statement curricula can substitute for self-play, with relevance to automated theorem proving and curriculum learning research.

## Evidence and limitations

Results are limited to miniF2F and some high-school competition problems; the post acknowledges a large gap to top students, with hard problems solved only occasionally rather than reliably. Findings reflect the time of reporting and do not necessarily represent current system capabilities.

[Source](https://openai.com/index/formal-math)
