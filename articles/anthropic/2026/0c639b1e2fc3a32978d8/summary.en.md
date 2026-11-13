---
article_id: 0c639b1e2fc3a32978d8
source_content_hash: e60160dca9f0a8008992195631dc2fd22d6ab7af927eb3cc0756d967b79fe2f3
source_summary_hash: ded04541323cd6f75de658d163d7823262521a09d78c234b1b816eca9751b4ff
generated_at: '2026-11-13T10:48:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We find that a small, constant number of poisoned examples is sufficient
  to install a backdoor
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 00f89224db3fc5bd81ebd502b4b591a3237d2b2e0b4e6ef65c4694ff0c8dcda4
---

# Poisoning Fine-tuning Datasets of Constitutional Classifiers

The research examined whether attackers could plant a backdoor in Constitutional Classifiers via small amounts of fine-tuning data poisoning without clearly degrading ordinary robustness. In the tested Qwen3 8B classifier, roughly 32 poisoned samples sufficed to install a backdoor, and the required count did not grow with test training-set size. Correctly labeled prompt-injection or near-trigger samples sometimes masked the robustness drop; internal experiments with a Haiku 4.5 classifier also found that 32 to 128 poisoned samples could form an effective backdoor.

## Practical use

A research reference for data-access management and deployment acceptance testing of safety classifiers: normal performance on a fixed adversarial set does not rule out training-data backdoors.

## Evidence and limitations

Evaluation used a fixed adversarial set rather than iterative human red-teaming, and internal experiments used only one trial per poisoning amount. Triggers resemble prompt injections, so results do not directly generalize to arbitrary triggers, pretraining poisoning, or real deployments.

[Source](https://alignment.anthropic.com/2026/backdooring-classifiers)
