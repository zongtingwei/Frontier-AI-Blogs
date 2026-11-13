---
article_id: 9c25f4ae7a186d68926f
source_content_hash: 848a58c9555012a3bc37659c3e0b1cb10de589d61fb8633179903a0801961687
source_summary_hash: 541649c594876cd7d68ab677e08071241a18fe3f1db916cd7db13ee1411d411e
generated_at: '2026-11-13T10:46:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our largest planned frontier RL run remains on hold while we conduct
  smaller-scale training and evaluations
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:52+00:00'
  input_hash: 06c635ca7836cdc1afa7556977b53c504cf30304280319cfac1ab7af12ace503
---

# Pacing model development in an era of cyber-critical capabilities

OpenAI reports that, after security incidents and preliminary evidence that Astra might reach a cyber-critical capability threshold, it paused reinforcement learning training of a planned new model for two weeks, with its largest planned run still on hold. The article describes workload and network isolation, per-token activation monitoring, automated investigations, and expanded alignment-training coverage; at the time monitoring was estimated to add roughly 20% of the monitored inference compute, and some workloads awaited restoration after meeting new safety requirements.

## Practical use

Offers concrete reference for frontier-model development governance, showing how training pauses, isolation measures, alert escalation, and alignment-evidence requirements can be combined into the development process.

## Evidence and limitations

The capability judgment about Astra is still preliminary evidence without full evaluations in the article; the monitoring cost is an estimate and alert time limits are process goals, so this does not establish that safeguards are adequately validated.

[Source](https://openai.com/index/pacing-model-development-cyber-capabilities)
