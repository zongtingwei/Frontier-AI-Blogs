# Introducing SWE-bench Verified

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-08-13

SWE-bench Verified selects 500 human-verified tasks from the original benchmark, excluding problems like underspecified descriptions and unfair tests, and pairs them with a Docker-based evaluation environment for reproducibility. 93 developers reviewed 1,699 randomly sampled tasks, each labeled by three annotators and filtered by the most severe opinion. The official report says GPT-4o with the best tested open-source agent scaffold scored 33.2%, up from 16% on the original set, while stressing the need to account for how data filtering affects scores.

## Practical use

Provides methods for coding-agent evaluation including sample review, test validity checks, and difficulty-stratified analysis, and reminds readers that capability assessment should consider both the model and the agent scaffold.

## Evidence and limitations

Conservative filtering may discard valid tasks and shift the difficulty distribution. The data comes from public Python repositories, with training-contamination risk, and static test pass rates do not fully represent real engineering ability or model autonomy risk.

[Source](https://openai.com/index/introducing-swe-bench-verified)
