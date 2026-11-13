# The Hot Mess of AI: How Does Misalignment Scale with Model Intelligence and Task Complexity?

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using bias–variance decomposition to separate systematic from inconsistent errors, the study examines reasoning, coding, safety evaluations, and synthetic optimization tasks, finding that the longer the reasoning or action sequence, the larger the variance share of errors. Greater model capability usually lowers total error but does not guarantee the remaining errors are more consistent; models extending their own reasoning differ from those with actively raised reasoning budgets. The authors recommend monitoring unreliable behavior on long tasks alongside training objective specification and reward-hacking risks.

## Practical use

Provides an analytical framework for safety evaluations separating error frequency from error composition, useful for studying long-horizon agent stability and comparing the role of multi-sample aggregation.

## Evidence and limitations

The decomposition requires clear answers, unit tests, or objective functions, making open-ended goals and hidden intent hard to measure. Current experiments cannot prove that future capable AI will never systematically pursue wrong objectives.

[Source](https://alignment.anthropic.com/2026/hot-mess-of-ai)
