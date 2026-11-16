# Introducing Gemini 3.5 Flash Cyber

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-21

The blog introduces Gemini 3.5 Flash Cyber, a lightweight cybersecurity model fine-tuned from 3.5 Flash to find, validate, and patch vulnerabilities quickly, callable multiple times by CodeMender to scan vast code paths. Benchmarks: on CyberGym, a configuration calling the model up to five times per final report achieved competitive performance against significantly larger models (competitor scores self-reported); on an independent Big Sleep evaluation targeting Chrome and Safari, it significantly surpassed mainline 3.5 Flash and 3.6 Flash; it showed a significant uplift over 3.5 Flash on Chrome's production commit scanning pipeline; and on the V8 JavaScript Engine with a fixed number of invocations it found 55 unique confirmed issues versus 47 for 3.5 Flash and 36 for Opus 4.6. It is already used across Google's internal Chrome, Android, Cloud, Ads, and YouTube codebases, and in one case uncovered remote code execution and memory-corruption vulnerabilities in 2 hours.

## Practical use

Provides benchmark data and real deployment cases for a lightweight security model in frequent scans and commit pipelines, useful for assessing the feasibility of low-cost, high-frequency vulnerability scanning architectures.

## Evidence and limitations

CyberGym competitor results are provider self-reported; several benchmarks used undisclosed vulnerabilities and the V8 test was limited to a fixed number of invocations; the model is available only to governments and trusted partners via a limited-access pilot, and some newer competitor models were excluded from comparisons for refusing tasks due to safety guardrails.

[Source](https://deepmind.google/blog/introducing-gemini-3-5-flash-cyber)
