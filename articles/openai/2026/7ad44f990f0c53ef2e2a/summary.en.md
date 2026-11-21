---
article_id: 7ad44f990f0c53ef2e2a
source_content_hash: 4ac6d46a15e9fc86b4613b21a96b1769fc1fd13bbfb48dfd2133882f2dd259d0
source_summary_hash: f44231e302adc17390a9a04dded0691e63685ee9ae3e2d472394314365a4f085
generated_at: '2026-11-21T03:17:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the average attack success rate fell from 54.0% against GPT‑6 Astra
  with its original safeguards to 0.2%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:08+00:00'
  input_hash: 1a68a8750b9ecbaa01e77273e657e270edee3aebaa624882f5855c742816efa6
---

# Combatting Adversarial Distillation

OpenAI describes the risk of adversarial distillation: attackers train new models on frontier-model outputs to bypass the original model's safety guardrails, particularly by extracting chain-of-thought (protected reasoning), a high-value training asset. Its defenses operate at two levels—request-level and action-level—including adversarial training, input/output classifiers, API restrictions (binding reasoning to sessions and discarding reasoning after message rewriting), and cross-account investigation and enforcement. In internal adaptive black-box red-team evaluations, after updated safeguards GPT-6.2 Astra's average attack success rate for extracting protected reasoning from earlier requests fell from 54.0% on GPT-6 Astra to 0.2%, and from current requests from 22.9% to 0.9%. Internal distillation experiments showed that student models fine-tuned on exact reasoning traces outperformed those trained on reasoning summaries under supervised fine-tuning and large reasoning budgets.

## Practical use

Useful for understanding concrete distillation attack paths and the engineering of reasoning-trace protection (classifiers, API session binding, rewrite-and-discard policies), plus four transferable recommendations for model developers: protect private reasoning throughout, store successful attacks as regression tests, combine request-level and action-level defenses, and coordinate standards across partners.

## Evidence and limitations

All evaluation numbers come from OpenAI's self-reported internal red-team and distillation experiments as of the blog's publication, not independent verification. Distillation capability-transfer conclusions rest on a specific student model and training recipe, and the blog itself notes further study of transfer in other settings is needed; enforcement and investigation details are disclosure-limited and specific attack samples are not public.

[Source](https://openai.com/index/combatting-adversarial-distillation)
