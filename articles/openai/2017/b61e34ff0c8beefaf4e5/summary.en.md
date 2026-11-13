---
article_id: b61e34ff0c8beefaf4e5
source_content_hash: ef291bd9ee4e09523d9deeff798b2c2306111743ae20bdd854271e19ca7df4bd
source_summary_hash: 0ac15375060db5d18006d5d3c2fa84c71781c277b33c13a2386aba03daf4901c
generated_at: '2026-11-13T10:56:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our threat model considers adversaries capable of introducing small
  perturbations to the raw input of the policy.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 88d96f5ca0f06ad4d928867ccc626766f621b24aaaf131fac767bfb4911f9ea7
---

# Adversarial attacks on neural network policies

The study extends adversarial example attacks from classification to neural network policies in reinforcement learning, examining test performance when an attacker applies small perturbations to the policy's raw input. The authors analyze a class of attacks in both white-box and black-box settings across tasks and training algorithms, reporting significant performance degradation in all tested policies, even when perturbations were imperceptible to humans.

## Practical use

It suggests that reinforcement learning evaluation should cover cases where observations are maliciously perturbed, rather than judging policy reliability only by reward in normal environments.

## Evidence and limitations

The threat model assumes the attacker can modify raw inputs, and the study covers only one class of attacks and the tested tasks. The abstract gives no perturbation thresholds, specific algorithm list, or magnitude of degradation.

[Source](https://openai.com/index/adversarial-attacks-on-neural-network-policies)
