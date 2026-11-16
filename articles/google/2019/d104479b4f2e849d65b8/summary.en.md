---
article_id: d104479b4f2e849d65b8
source_content_hash: 0a2710b4eb688b8379912774000abcfac75a97f25c77ee5d90b1a355beec3b33
source_summary_hash: e5a788739d69cdae172f33131748c18f307fb26b4d0624b2bbac73b6a40e0d92
generated_at: '2026-11-16T11:12:30+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The key idea is to actively synthesise the hypothetical behaviours
  from scratch
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:30+00:00'
  input_hash: dc108390dbfb1652573b06521fe08fcc3bfb417428862c27aaccf4ecdf958c77
---

# ReQueST Learns Human Objectives by Evaluating Hypothetical Behaviors

ReQueST addresses safe reinforcement-learning exploration with unknown unsafe states. It trains an initial-state generative model and a forward dynamics model on off-policy data, then uses trajectory optimization to synthesize four types of hypothetical behaviors: maximizing reward uncertainty, maximizing or minimizing predicted reward, and maximizing novelty. A user labels these behaviors to train a reward model, after which a model-predictive-control agent is deployed. In experiments with simulated users, it learned to detect unsafe states without visiting them, corrected reward hacking before deployment, achieved a 0% crash rate in the 2D navigation test, and outperformed adapted baselines in image-based Car Racing.

## Practical use

It provides a concrete combination of hypothetical-query synthesis, reward modeling, and model-based planning, with released code for research on safe exploration and experimental replication.

## Evidence and limitations

The evidence is limited to simulated users and simulated environments with relatively simple dynamics. The method depends on initial-state and dynamics models that can be difficult to acquire; the optimal trade-off between realism and informativeness and the usefulness of each query type vary by domain and data volume. Real physical systems were not tested.

[Source](https://deepmind.google/blog/learning-human-objectives-by-evaluating-hypothetical-behaviours)
