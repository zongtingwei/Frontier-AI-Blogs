---
article_id: aa725438d590ef1e5657
source_content_hash: 002e2c1b785f1e427c73326e9e723e2bac77f0a4d7fd0131d38949b8a82a3be9
source_summary_hash: 922e1218914582d6e40640dd72a3cddabc3960deea7b446b3cc0f31423da9cce
generated_at: '2026-11-13T10:56:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Yet even these specialized algorithms can easily be broken by giving
  more computational firepower to the attacker.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: cfd603ee44da83579e23c721d04eaed7f7cedb29b59bd5c44d97bd54f047c6a9
---

# Attacking machine learning with adversarial examples

The article explains how adversarial examples—deliberately crafted small input perturbations—trick image classifiers and reinforcement learning policies, including attack instances that remain effective after being printed and photographed. It analyzes the defenses of its time, such as adversarial training, defensive distillation, and gradient masking, arguing that hiding useful gradients does not eliminate misclassification regions and that attackers can still use surrogate models for transfer attacks. The core issue emphasized is whether a defense can withstand an adaptive attacker who knows its mechanisms.

## Practical use

Helps distinguish genuine robustness from apparent security caused merely by attacks being hard to optimize, and serves as a reference for designing evaluations that include black-box transfer and adaptive attacks.

## Evidence and limitations

Judgments about defense effectiveness reflect the research landscape at the article's time of publication; the self-driving road sign risk is a hypothetical scenario, not a verified real-world incident or attack result demonstrated in the article.

[Source](https://openai.com/index/attacking-machine-learning-with-adversarial-examples)
