# Pacing model development in an era of cyber-critical capabilities

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-18

OpenAI reports that its upcoming model Astra may reach the critical cybersecurity capability threshold in its Preparedness Framework, prompting it to slow scaling: pausing reinforcement learning training on the latest deployed model for two weeks and shelving its largest frontier RL runs. It has strengthened three safeguards: monitoring via multi-stage systems, from per-token activation classifiers up to automated investigation, aiming to alert within 30 minutes of concerning activity and pause affected work when false alarms cannot be confirmed; research environment controls requiring workload isolation (sandboxing), network isolation, and continuous security testing; and alignment measures extending reward model improvements, honesty training, and reduced speculation to more training stages. Monitoring overhead is estimated at roughly 20% of the monitored inference compute.

## Practical use

Shows concretely how a frontier lab operates when models approach critical cyber capability thresholds: training pauses and resumption conditions, multi-stage monitoring architecture and alerting flow, research environment isolation requirements, and how alignment techniques are deployed across training stages — a useful reference for AI safety governance and monitoring system design.

## Evidence and limitations

The content is self-reported by OpenAI: Astra's capability assessment is based on preliminary evidence, and the 20% monitoring overhead is the company's own estimate. Some system details and the OpenAI–Hugging Face incident technical report have not yet been released, and the measures' real-world effectiveness is not independently verified.

[Source](https://openai.com/index/pacing-model-development-cyber-capabilities)
