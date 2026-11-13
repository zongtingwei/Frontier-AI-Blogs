# Automated Alignment Researchers: Using large language models to scale scalable oversight

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-14

Anthropic ran nine Claude Opus 4.6 instances, each equipped with sandboxes, a shared forum, and evaluation tools, to autonomously explore methods for weak models to supervise stronger models. On a designated set of open-source model pairs, the automated research raised the PGR (the fraction of the gap between the weak teacher and the strong model's performance ceiling that is recovered) from a human baseline of 0.23 to 0.97, taking roughly 800 research hours and about $18,000. The best method transferred to math and code tasks with PGRs of 0.94 and 0.47 respectively, but produced no statistically significant improvement in a Claude Sonnet 4 production training trial.

## Practical use

Useful as a reference for automated research pipelines: the design uses diverse starting points, shared experimental results, independent evaluation, and held-out tasks to test whether methods generalize.

## Evidence and limitations

Weak-to-strong supervision is only a proxy task for scalable oversight, and PGR does not measure real alignment. The study deliberately chose easily auto-gradable problems, reward-hacking solutions were found and removed, and human review of methods and results is still required.

[Source](https://www.anthropic.com/research/automated-alignment-researchers)
