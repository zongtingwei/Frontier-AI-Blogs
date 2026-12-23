# Bringing real-time security oversight to AI agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

Google DeepMind introduces a built-in security oversight agent for AI agents using a hybrid defense: most decisions are made in code, with AI invoked only for targeted checks, combined with tools like Open Source Insights to block known malicious code and trace data provenance within a session. It inspects agents' real multi-step actions: routine operations pass silently, detected threats are designed to be blocked automatically, and high-risk actions (such as sending data to unknown sites) are designed to pause for approval or stop. The company reports roughly 4x fewer successful attacks than pure AI monitoring and nearly 3x fewer than existing protections alone in adversarial and third-party testing, with about 99% of internal Google operations uninterrupted.

## Practical use

Shows how to build a runtime protection layer for agents using rule-based code plus selective AI calls, usable as a reference architecture for prompt injection defenses and safety approval mechanisms.

## Evidence and limitations

Results come from Google's self-reported deployment data, adversarial testing, and third-party evaluations, constituting an early assessment rather than a mature product; the company explicitly states no single safeguard can stop all attacks.

[Source](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents)
