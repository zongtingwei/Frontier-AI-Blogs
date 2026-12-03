# Momentic builds software tests that adapt as products change

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-02

This post describes how Momentic built an AI testing product using GPT-6.2 Sol and GPT-6 Luna: self-maintaining test suites that automatically update tests after product changes, plus an AI QA engineer named Mo that runs bug bashes and reproduces bugs on web, mobile, and desktop apps. According to the company, from September to November 2026 it tested 1.2 million commits and ran over 3.6 million tests for customers. On its public benchmark QA Bench, Mo reportedly found 4.6 times as many labeled bugs as Claude Code's best configuration.

## Practical use

Useful for understanding intent-based rather than selector-based AI testing architecture (sub-agent division of labor like AI Actions, failure classification, and auto-repair) and the QA Bench evaluation methodology, informing test-automation tool selection and QA process redesign.

## Evidence and limitations

The figures are Momentic self-reported operating metrics for September–November 2026. QA Bench results cover only four open-source apps, withhold source code, and use timed comparisons; the 4.6x figure is company-reported and not independently verified.

[Source](https://openai.com/business/customer-stories/momentic)
