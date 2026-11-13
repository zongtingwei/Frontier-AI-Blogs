# Raising the bar on SWE-bench Verified with Claude 3.5 Sonnet

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-06

The article reports that an upgraded Claude 3.5 Sonnet, with a simple prompt plus Bash and file-editing tools, achieved a 49% solve rate on SWE-bench Verified, up from the 45% best result cited earlier. The authors stress that the benchmark evaluates the model plus agent scaffolding jointly, and share tool-design details like absolute paths and unique-match string replacement, plus the iterative solve loop of reproducing issues, editing code, and running tests.

## Practical use

Offers concrete interface-design lessons for building coding agents, and explains why tool descriptions, error-proofing, and the evaluation environment significantly affect results.

## Evidence and limitations

Evaluation was limited to the five hundred human-filtered tasks; long trajectories are costly, environment issues and hidden tests affect scores, the implementation lacks image viewing, and the result does not equal general software-development reliability.

[Source](https://www.anthropic.com/research/swe-bench-sonnet)
