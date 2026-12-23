---
article_id: 9c25f4ae7a186d68926f
source_content_hash: f97987a84e83560dd97f866461ff425b1b24de12d99e030dc88e3bf109adeceb
source_summary_hash: b607e9022498df538986e6e56939d177f1734610c18ddba88f25ee2209b4edda
generated_at: '2026-12-23T01:40:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We aim to issue an alert within 30 minutes after concerning activity
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:42+00:00'
  input_hash: 452e011ea43c540162673d244a24cb461ef8b83f3eda819292392f74d766d6b4
---

# Pacing model development in an era of cyber-critical capabilities

OpenAI reports that its upcoming model Astra may reach the critical cybersecurity capability threshold in its Preparedness Framework, prompting it to slow scaling: pausing reinforcement learning training on the latest deployed model for two weeks and shelving its largest frontier RL runs. It has strengthened three safeguards: monitoring via multi-stage systems, from per-token activation classifiers up to automated investigation, aiming to alert within 30 minutes of concerning activity and pause affected work when false alarms cannot be confirmed; research environment controls requiring workload isolation (sandboxing), network isolation, and continuous security testing; and alignment measures extending reward model improvements, honesty training, and reduced speculation to more training stages. Monitoring overhead is estimated at roughly 20% of the monitored inference compute.

## Practical use

Shows concretely how a frontier lab operates when models approach critical cyber capability thresholds: training pauses and resumption conditions, multi-stage monitoring architecture and alerting flow, research environment isolation requirements, and how alignment techniques are deployed across training stages — a useful reference for AI safety governance and monitoring system design.

## Evidence and limitations

The content is self-reported by OpenAI: Astra's capability assessment is based on preliminary evidence, and the 20% monitoring overhead is the company's own estimate. Some system details and the OpenAI–Hugging Face incident technical report have not yet been released, and the measures' real-world effectiveness is not independently verified.

[Source](https://openai.com/index/pacing-model-development-cyber-capabilities)
