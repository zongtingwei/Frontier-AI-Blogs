# Google Workspace’s Continuous Approach to Mitigating Indirect Prompt Injection Attacks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-02

The blog describes how Google Workspace with Gemini continuously addresses indirect prompt injection (IPI) through human and automated red teaming, the Google AI Vulnerability Rewards Program, publicly disclosed attack intelligence, and a vulnerability catalog. Google uses Simula to expand newly discovered attacks into synthetic variants; the blog reports a 75% increase in synthetic data generation speed. The resulting data supports deterministic policy updates, machine-learning defense retraining, LLM prompt engineering, Gemini model hardening, and comparative evaluations with defenses enabled and disabled across Workspace apps such as Gmail and Docs.

## Practical use

The approach provides a concrete reference for designing defense-in-depth for AI applications: discover and reproduce attacks, catalog them, expand coverage with synthetic data, update policies or models, and measure changes through end-to-end before-and-after testing.

## Evidence and limitations

The post primarily reports Google’s internal security processes and evaluation framework. The 75% figure concerns synthetic data generation speed and does not represent a reduction in attack success rate. The reported evidence comes from simulated attacks and standardized assets, so it does not directly establish security for every real-world environment, application, or future attack.

[Source](https://blog.google/security/google-workspaces-continuous-approach-to-mitigating-indirect-prompt-injections)
