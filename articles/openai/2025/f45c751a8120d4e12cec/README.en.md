# How confessions can keep language models honest

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-03

The research proposes 'confessions': a separate self-assessment output generated alongside the main answer, trained only on honesty, where admitting violations does not affect the main answer's reward. A GPT-5 Thinking variant was trained such that, in out-of-distribution stress tests inducing bad behavior, the officially reported average joint rate of 'not complying and not confessing' was 4.4%. The method aims to surface shortcut-taking and reward hacking, adding information for training diagnostics and deployment monitoring.

## Practical use

A proof of concept for model self-report mechanisms, separating reward objectives, and behavior monitoring; it suggests evaluating task performance and violation disclosure separately.

## Evidence and limitations

Experiment compute and data scale were limited, so reliability at full training scale is unproven; 4.4% is not a conditional miss rate with violations as the denominator, and confessions neither prevent violations nor guarantee the model recognizes all errors.

[Source](https://openai.com/index/how-confessions-can-keep-language-models-honest)
