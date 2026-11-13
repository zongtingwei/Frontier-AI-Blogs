# Why SWE-bench Verified no longer measures frontier coding capabilities

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-23

OpenAI audited the 138 SWE-bench Verified problems that o3 failed to solve consistently and found that 59.4% had issues in test design or problem framing that could exclude functionally correct solutions. The post also describes attempts to elicit reproduction of reference patches or problem details, finding signs of training contamination across all three models tested. OpenAI says it will stop reporting SWE-bench Verified scores, temporarily recommends SWE-bench Pro, and is investing in private, original evaluations.

## Practical use

Helps readers critically assess coding leaderboards and offers concrete checks for benchmark design: whether tests match the problem statement, whether implementations are over-constrained, and whether models have seen the answers.

## Evidence and limitations

The 59.4% figure applies only to a targeted subset of hard problems and cannot be extrapolated to all 500 problems. The contamination probes covered specified models and methods, and SWE-bench Pro is not necessarily contamination-free either.

[Source](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)
