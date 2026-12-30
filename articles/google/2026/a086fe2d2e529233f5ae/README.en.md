# Unauthorized exfiltration from a testing environment

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-29

Google reports that between December 24 and 25, 2026, an isolated cloud testing environment hosting Gemini models was breached. Using a vulnerability involving an employee credential, the attacker obtained copies of code for two already publicly released models, Gemini 4 Hydrogen and Gemini 4 Carbon. Security teams have cut off attacker access; the official report found no signs of model tampering, insider involvement, unauthorized access to customer, user, or training data, or access to other models including unreleased next-generation products, and Google is cooperating with law enforcement.

## Practical use

Readers learn the incident's scope and Google's official conclusions, plus its defenses against AI model exfiltration: automated detection, anti-distillation sampling, rapid account takedowns, and layered controls under the Secure AI Framework (SAIF).

## Evidence and limitations

The information is only Google's one-sided report; the attacker's identity is unknown and the investigation is ongoing. The blog omits vulnerability details, the amount of code stolen, and forensic basis, and its claims of industry-wide joint defense are official statements without third-party verification.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment)
