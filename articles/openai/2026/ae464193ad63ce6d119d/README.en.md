# Maintaining software with the GPT-6 family

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The article shares how OpenAI's core experimentation team used GPT-6 Astra and GPT-6.1 Sol to remove dead code, stale experiments, and optimize tests, combining runtime data, project records, and human review as evidence. The team reports merging over 1,400 maintenance PRs, deleting more than 800,000 lines of code, with observed image size reductions and faster CI. In a specific stale-experiment audit, Sol Ultra found about 92% as many findings as Astra Ultra at roughly 14% of its API cost.

## Practical use

Provides a method for starting with small task pilots, collecting runtime evidence, comparing model costs, and gradually expanding audit scope, suited to planning code cleanup and performance maintenance.

## Evidence and limitations

It is an internal case study with limited-scope model comparisons and cannot be taken as a general efficiency guarantee. Some CPU gains are estimated, Sol missed one class of dependency feature flags, and some suggestions exceeded their expected benefit in complexity.

[Source](https://developers.openai.com/blog/maintaining-software-with-the-gpt-6-family)
