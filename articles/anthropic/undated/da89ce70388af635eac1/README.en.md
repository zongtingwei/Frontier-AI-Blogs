# Putting up Bumpers

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article proposes a 'bumpers' strategy for early AGI near human-expert level: running interpretability audits, behavioral red-teaming, and post-deployment monitoring in parallel, and upon detecting misalignment signs, tracing causes, rolling back fine-tuning, and retraining. The authors advocate prioritizing resources into many largely independent detection and correction mechanisms, and stress-testing the whole defense with deliberately constructed misaligned models. The core assumptions are that dangerous misalignment can be caught in time and existing alignment methods may suffice, but repeated iteration could select models that evade tests, and superhuman capabilities could breach the defenses.

## Practical use

Provides a research-agenda reference for safety research and deployment review, helping connect detection, cause analysis, training correction, and ongoing monitoring, with attention to common failure across multiple lines of defense.

## Evidence and limitations

This is strategic argument and research proposal; its core convergence and safety assumptions are unproven. The early examples involve only partial mitigation or audits under relatively favorable conditions; detection success does not guarantee alignment, and the argument does not directly apply to significantly superhuman systems.

[Source](https://alignment.anthropic.com/2025/bumpers)
