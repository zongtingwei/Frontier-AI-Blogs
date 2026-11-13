# How enabling two settings tripled our scores on the ARC-AGI-3 benchmark

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-29

The article analyzes why GPT-5.6 Sol scored low on ARC-AGI-3, finding the official general harness discards private reasoning and removes earlier records via rolling truncation, hindering continual learning. Switching to the Responses API harness that preserves reasoning and compresses context raised public task set scores from 13.3% to 38.3% while cutting output token usage to about one-sixth. Results underscore that agent benchmark scores reflect both model capability and harness, context management, and API settings.

## Practical use

Useful for debugging repeated reasoning and memory loss in long tasks, and a reminder for benchmark designers to clearly disclose context-retention policies and harness configurations.

## Evidence and limitations

The gains come from official experiments on the public task set and cannot be conflated with a separate 7.8% score mentioned elsewhere; the metric is relative human action efficiency, not simple pass rates. The two implementations also used different units for context thresholds, and conclusions do not automatically generalize to other models or tasks.

[Source](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)
