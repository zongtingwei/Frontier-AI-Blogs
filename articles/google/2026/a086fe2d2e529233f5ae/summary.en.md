---
article_id: a086fe2d2e529233f5ae
source_content_hash: 24b44ce3025a811fdf418a07b9fe7c17df521d0f2aefcf14fae223fba2d82835
source_summary_hash: 75d1348b9d133558352e045f0ab5a3bcb5417b85828b0f0cc74382ba41b3f386
generated_at: '2026-12-30T03:12:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The attacker exploited a vulnerability involving an employee credential
  to obtain copies of code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-30T03:13:13+00:00'
  input_hash: 873b1b2d0509b18ce6a49b320abef8446c331e568a8292450d6312bb5588ef1f
---

# Unauthorized exfiltration from a testing environment

Google reports that between December 24 and 25, 2026, an isolated cloud testing environment hosting Gemini models was breached. Using a vulnerability involving an employee credential, the attacker obtained copies of code for two already publicly released models, Gemini 4 Hydrogen and Gemini 4 Carbon. Security teams have cut off attacker access; the official report found no signs of model tampering, insider involvement, unauthorized access to customer, user, or training data, or access to other models including unreleased next-generation products, and Google is cooperating with law enforcement.

## Practical use

Readers learn the incident's scope and Google's official conclusions, plus its defenses against AI model exfiltration: automated detection, anti-distillation sampling, rapid account takedowns, and layered controls under the Secure AI Framework (SAIF).

## Evidence and limitations

The information is only Google's one-sided report; the attacker's identity is unknown and the investigation is ongoing. The blog omits vulnerability details, the amount of code stolen, and forensic basis, and its claims of industry-wide joint defense are official statements without third-party verification.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment)
