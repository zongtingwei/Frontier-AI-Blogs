# Graphite speeds up code review by 40x with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Graphite built an AI code reviewer on Claude that splits analysis into discrete steps and filters comments through voting, reasoning, and self-checking, focusing on objective defects and generating fix suggestions. The team evaluated models using 500 pull requests containing synthetic and real cases. The company reports feedback time fell from an hour to 90 seconds, a 96% positive rating for AI comments, a 67% suggestion acceptance rate, and about one-fifth of pull requests receiving actionable feedback.

## Practical use

Offers evaluation and implementation guidance for code review tools: build a dataset with known defects, reduce subjective noise, and separately track feedback speed, user ratings, and suggestion acceptance.

## Evidence and limitations

The 40x figure refers to feedback wait time, not proportional reduction of the full review or development cycle. Positive ratings, acceptance rates, and comment coverage do not substitute for defect recall or false positive rates, nor alone prove parity with human review.

[Source](https://claude.com/customers/graphite)
