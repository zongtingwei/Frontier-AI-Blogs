# How CircleCI built a code validation agent with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article describes how CircleCI used the Claude Agent SDK to build Chunk, an agent that reads build logs and historical test results and fixes maintenance issues in sandboxes created per customer configuration. Changes are validated by CI pipelines, with the agent iterating on failures before submitting pull requests that pass checks. The company reports that over 80% of tasks are automatically triggered by failures and that the rate of tasks converting to completed pull requests has more than doubled since launch; predictive test selection also reduces test time.

## Practical use

Offers a reusable engineering pattern: use an existing CI environment as the basis for execution and validation, connecting fix generation, test feedback, and human code review.

## Evidence and limitations

Passing pipelines only means configured checks were satisfied, not that the code is fully correct; the 75% average test-time reduction corresponds to Smarter Testing and cannot be fully attributed to Claude's fix capability.

[Source](https://claude.com/customers/circleci)
