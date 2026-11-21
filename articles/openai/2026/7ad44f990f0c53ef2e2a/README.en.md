# Combatting Adversarial Distillation

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

OpenAI describes the risk of adversarial distillation: attackers train new models on frontier-model outputs to bypass the original model's safety guardrails, particularly by extracting chain-of-thought (protected reasoning), a high-value training asset. Its defenses operate at two levels—request-level and action-level—including adversarial training, input/output classifiers, API restrictions (binding reasoning to sessions and discarding reasoning after message rewriting), and cross-account investigation and enforcement. In internal adaptive black-box red-team evaluations, after updated safeguards GPT-6.2 Astra's average attack success rate for extracting protected reasoning from earlier requests fell from 54.0% on GPT-6 Astra to 0.2%, and from current requests from 22.9% to 0.9%. Internal distillation experiments showed that student models fine-tuned on exact reasoning traces outperformed those trained on reasoning summaries under supervised fine-tuning and large reasoning budgets.

## Practical use

Useful for understanding concrete distillation attack paths and the engineering of reasoning-trace protection (classifiers, API session binding, rewrite-and-discard policies), plus four transferable recommendations for model developers: protect private reasoning throughout, store successful attacks as regression tests, combine request-level and action-level defenses, and coordinate standards across partners.

## Evidence and limitations

All evaluation numbers come from OpenAI's self-reported internal red-team and distillation experiments as of the blog's publication, not independent verification. Distillation capability-transfer conclusions rest on a specific student model and training recipe, and the blog itself notes further study of transfer in other settings is needed; enforcement and investigation details are disclosure-limited and specific attack samples are not public.

[Source](https://openai.com/index/combatting-adversarial-distillation)
