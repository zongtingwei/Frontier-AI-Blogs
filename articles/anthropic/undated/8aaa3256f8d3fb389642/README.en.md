# Transformer Circuit Exercises

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This set of companion exercises has readers write attention head weights by hand to ground understanding of Transformer algorithms in concrete parameters. Starting from the roles of query, key, value, and output matrices, it covers low-rank matrices, cross-layer information transfer, and how two previous-token attention heads compose copy behavior spanning two tokens. Later exercises construct two induction-head mechanisms based on positional pointer arithmetic and copying of prior content, with worked solutions.

## Practical use

Suited for self-study or course exercises, using matrix construction to check whether understanding of the residual stream, attention head composition, and induction mechanisms is concrete and complete.

## Evidence and limitations

The exercises use specified dimensions, basis vectors, and positional encoding assumptions; some constructions do not apply to mechanisms where positional information cannot enter value projections, so they should not be taken directly as the actual circuits of all trained models.

[Source](https://transformer-circuits.pub/2021/exercises/index.html)
