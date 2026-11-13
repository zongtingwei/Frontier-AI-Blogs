# JioStar's chief architect on AI discovery at 500M-user scale

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-11

The interview describes how JioStar, on a platform serving more than 500 million consumers, took roughly eight weeks to integrate an OpenAI API-based conversational assistant for video and cricket-statistics discovery into JioHotstar, covering more than fifteen languages. The chief architect stresses the joint trade-offs among accuracy, latency, and cost, and shares experience with domain experts participating in evaluation, dividing work between model generation and verification, setting scope guardrails, and monitoring in production, arguing value should be judged by actual business results rather than the amount of code generated.

## Practical use

Useful for large-scale consumer app teams, especially on scoping multilingual voice retrieval, expert-seeded evaluation sets, verifying the model's own reliability, and closing online feedback loops.

## Evidence and limitations

This is an architect interview with no disclosed assistant user counts, accuracy, latency, or cost measurements; the platform's total users and sports-streaming concurrency cannot be taken as the assistant's usage scale or validation.

[Source](https://openai.com/index/jiostar-vijay-seshadri)
