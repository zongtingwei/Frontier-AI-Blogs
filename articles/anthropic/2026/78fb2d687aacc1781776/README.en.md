# Claude in Chrome Is Generally Available: In-Browser Automation and Prompt Injection Defenses

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-26

The blog announces that Claude in Chrome has moved from pilot to general availability for all paid Claude plans. The extension can view pages across tabs, read and write text, click links, fill in forms, and perform autonomous actions. Safety measures include adversarial training against prompt injection attacks, a probes classifier that scans tool results, and a safety classifier that checks whether actions match the user's request before execution. Official evaluations report that with probes and the safety classifier in place, attack success rates dropped to 0% for Sonnet 5, Opus 5, and Mythos 5, 0.3% for Fable 5, and 16.7% for Opus 4.5.

## Practical use

Explains the extension's feature scope, autonomous operation mode, and enterprise domain-control configuration, along with Anthropic's specific descriptions of its prompt injection defenses and attack success rate evaluation data.

## Evidence and limitations

The evaluation figures are Anthropic's self-reported results from its internal harness and red-team attack library; attack success rates are based on model versions current as of November 2025. The blog acknowledges that prompt injection remains an evolving threat, and all successful attacks were manually confirmed low-severity scenarios. At the time, the tool did not support other Chromium browsers or mobile devices.

[Source](https://claude.com/resources/articles/claude-in-chrome-generally-available)
