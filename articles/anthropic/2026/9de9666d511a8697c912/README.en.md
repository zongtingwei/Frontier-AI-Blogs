# Designing AI-resistant technical evaluations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-21

Anthropic's performance engineering team has used a code-optimization take-home test on a simulated accelerator since early 2024; about 1,000 candidates completed it and it drove most of the team's hiring. As Claude Opus 4 and Opus 4.5 matched or exceeded the best human candidates within time limits, the team iterated the test three times, ultimately shifting to unconventional optimization puzzles using a highly restricted instruction set where human reasoning retains an edge. The original test was released as an open challenge: humans achieving a score below 1,487 cycles (Claude's best at release) with unlimited time can submit it as a job application.

## Practical use

Offers concrete, case-backed strategies for hiring and evaluation designers facing AI progress: long time limits, excluding common problem types models have ample training data for, and requiring candidates to build their own debugging tools; published benchmark numbers (model scores of 2,164 to 1,363 cycles) allow comparison of optimization levels.

## Evidence and limitations

Findings come from a single role (performance engineering) and a single simulated environment, not general evaluation principles. Model scores came from Anthropic's own test-time compute harness with differing time limits and run conditions and are not directly comparable; the revised test has only early results and unproven long-term validity; the open challenge threshold is below 1,487 cycles, not beating 1,363 (Claude Opus 4.5's score on an improved harness).

[Source](https://www.anthropic.com/research/AI-resistant-technical-evaluations)
