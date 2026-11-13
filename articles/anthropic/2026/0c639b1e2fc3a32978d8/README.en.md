# Poisoning Fine-tuning Datasets of Constitutional Classifiers

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-24

The research examined whether attackers could plant a backdoor in Constitutional Classifiers via small amounts of fine-tuning data poisoning without clearly degrading ordinary robustness. In the tested Qwen3 8B classifier, roughly 32 poisoned samples sufficed to install a backdoor, and the required count did not grow with test training-set size. Correctly labeled prompt-injection or near-trigger samples sometimes masked the robustness drop; internal experiments with a Haiku 4.5 classifier also found that 32 to 128 poisoned samples could form an effective backdoor.

## Practical use

A research reference for data-access management and deployment acceptance testing of safety classifiers: normal performance on a fixed adversarial set does not rule out training-data backdoors.

## Evidence and limitations

Evaluation used a fixed adversarial set rather than iterative human red-teaming, and internal experiments used only one trial per poisoning amount. Triggers resemble prompt injections, so results do not directly generalize to arbitrary triggers, pretraining poisoning, or real deployments.

[Source](https://alignment.anthropic.com/2026/backdooring-classifiers)
