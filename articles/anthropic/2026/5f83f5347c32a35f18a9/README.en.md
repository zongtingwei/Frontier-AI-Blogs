# Discovering cryptographic weaknesses with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-28

Researchers used Claude Mythos Preview to improve a key-recovery attack on the post-quantum signature candidate HAWK and to discover a new attack on seven-round AES. The former exploits special symmetries in lattices to reduce attack complexity; the latter, via a method called the Möbius Bridge, speeds up an existing attack roughly 200 to 800 times. Each study cost about $100,000 in API usage, with the model doing much exploration but substantial human verification still required; the team also released CryptanalysisBench.

## Practical use

Provides a workflow reference for AI-assisted cryptanalysis, showing collaboration between literature search, mathematical reasoning, computational verification, and human review, and highlighting verification capability as a potential bottleneck.

## Evidence and limitations

The HAWK attack remains exponential in complexity, larger keys are still impractical to attack, and the result does not generalize to other lattice schemes. The AES result applies only to the reduced seven-round version and relies on unrealistic quantities of chosen plaintexts; the article states neither result requires changes to production systems and full AES was not broken.

[Source](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)
