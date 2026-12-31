# Momentic builds self-adapting software tests with GPT-6.2 Sol and GPT-6 Luna

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-02

Momentic builds self-maintaining test suites on GPT-6.2 Sol and GPT-6 Luna: engineers describe goals in natural language, and three agent types—AI Actions, failure classification, and auto-repair—run tests, diagnose failures, and update tests as product UIs change. Its AI QA engineer Mo can run bug bashes on web, mobile, and desktop apps, filing bugs with reproduction steps, logs, and screen recordings, and convert bugs into regression tests. The company reports testing 1.2 million commits and running over 3.6 million tests from September to November 2026, and on its own QA Bench Mo found 4.6x as many labeled bugs as Claude Code's best setup.

## Practical use

Shows a concrete approach to intent-driven testing replacing selector-based scripts, the multi-sub-agent architecture, and the benchmark design of QA Bench (four open-source apps, equal time limits, no source-code access, human-labeled scoring), useful for evaluating and comparing AI testing tools.

## Evidence and limitations

The usage figures and 4.6x comparison are Momentic's own self-reported results from a self-built benchmark, covering only four open-source apps and a specific time window, with no third-party audit. Product capabilities reflect the blog at time of writing and may not match current availability.

[Source](https://openai.com/business/customer-stories/momentic)
