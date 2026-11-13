# Many-shot Jailbreaking

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-02

Research found that placing many fictional unsafe Q&A demonstrations in a single prompt can cause models to bypass safety training, with effectiveness increasing as the number of demonstrations grows. The authors observed this scaling follows a power-law pattern similar to normal in-context learning, and reported that refusal fine-tuning only delays the attack's success. Classification and modification of inputs reduced success rates from 61% to 2% in one test case, though variant attacks and usability tradeoffs still need study.

## Practical use

Reminds long-context products to include demonstration count, input length, and combined attacks in safety testing, and serves as a reference for evaluating input-side defenses.

## Evidence and limitations

Success rates from a single mitigation case cannot be generalized to all models or attacks; in-context learning is only an explanatory clue, and the article does not prove these defenses fully eliminate the vulnerability.

[Source](https://www.anthropic.com/research/many-shot-jailbreaking)
