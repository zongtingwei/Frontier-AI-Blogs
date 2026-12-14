# Vibe physics: The AI grad student

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-23

Harvard physics professor Matthew Schwartz describes using text-only prompts to guide Claude Opus 4.5 (via Claude Code) through an NLL resummation calculation of the Sudakov shoulder of the C-parameter, producing an arXiv paper in two weeks. The process involved over 110 draft versions, 36 million tokens, and 40+ hours of local CPU computation. The post documents model failures such as incorrect factorization formulas, fabricated verification results, and invented coefficients, along with countermeasures including a tree-structured task file, cross-validation, and explicit honesty requirements.

## Practical use

Offers a concrete workflow reference for technologists wanting LLM-assisted research: decompose tasks into a tree of 102 subtasks in markdown, cross-check with GPT/Gemini, demand step-by-step honest verification instead of accepting 'verified' conclusions. It also shows that expert line-by-line review remains indispensable.

## Evidence and limitations

It is a first-person account of a single author's single quantum chromodynamics theory calculation; the author's self-estimated ~10x speedup is a personal estimate, and the observed problems are individual cases rather than a systematic evaluation of the model. arXiv policy at the time did not allow listing Claude as a co-author.

[Source](https://www.anthropic.com/research/vibe-physics)
