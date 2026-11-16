# Gemini 2.5 Safeguards Against Indirect Prompt Injection

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-20

The blog introduces Lessons from Defending Gemini Against Indirect Prompt Injections, explaining how malicious instructions in retrieved content could induce agents to disclose data or misuse permissions. Automated red teaming showed that baseline defenses such as Spotlighting and Self-reflection became much less effective against adaptive attacks. The team then fine-tuned Gemini on realistic injection scenarios for model hardening. Google DeepMind reports a lower attack success rate without significantly affecting normal-task performance and recommends defense-in-depth with input/output checks and system guardrails.

## Practical use

It offers concrete guidance for agent security testing: static attacks are insufficient, evaluations should include attacks that adapt to defenses, and model hardening should be combined with layered system protections.

## Evidence and limitations

The findings come from Google DeepMind's own testing, and the blog provides no numerical attack-success or performance results. Model hardening does not confer complete immunity, so new vulnerabilities still require continuous adaptive evaluation.

[Source](https://deepmind.google/blog/advancing-geminis-security-safeguards)
