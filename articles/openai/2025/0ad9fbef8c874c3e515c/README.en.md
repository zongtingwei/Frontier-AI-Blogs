# Continuously hardening ChatGPT Atlas against prompt injection attacks

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-22

OpenAI trains automated attacker models with reinforcement learning, iteratively improving prompt injection attacks via target-agent trajectories in a simulator, then feeds findings into adversarial training and system-level defense updates. In a demonstration, the browser agent read a malicious email and deviated from the user's task by sending a resignation email; after the update, it identified the injection attempt. OpenAI positions this as an ongoing discover-fix-retest security mechanism and advises users to limit logged-in access, review confirmation requests, and define task scopes clearly.

## Practical use

Offers a reference for browser-agent security evaluation: test multi-step task hijacking, use full attack trajectories to improve models, monitors, and system defenses together, and shorten the cycle from vulnerability discovery to fix.

## Evidence and limitations

The article shows internal discovery-and-fix examples, without overall attack success rates or real-world incident reductions. Prompt injection remains an open problem, and one successful detection is not a deterministic safety guarantee.

[Source](https://openai.com/index/hardening-atlas-against-prompt-injection)
