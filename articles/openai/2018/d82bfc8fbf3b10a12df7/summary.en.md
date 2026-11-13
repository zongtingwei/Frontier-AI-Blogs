---
article_id: d82bfc8fbf3b10a12df7
source_content_hash: f4fb898e8b0f569c3a53945130fa42469eb3b81f56beefee192230b32e6158bb
source_summary_hash: 9e2003ebc16b4db57c8059f84cb8380ecc1aa15016a1995babdf38e8d32eeb04
generated_at: '2026-11-13T10:51:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our results show that HER can learn successful policies on most of
  the new robotics problems
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: 4e56d96c3bbfd7920c1a6c0376c1dc8eab384b393b39f3eaf788228f63b4a067
---

# Ingredients for robotics research

The article introduces eight robotics simulation environments based on Fetch and Shadow Hand, plus a Baselines implementation of Hindsight Experience Replay (HER). HER replays failed trajectories with the goals actually achieved, giving agents learning signal from sparse rewards; the team reported that DDPG with HER performed well on most new tasks. The article also suggests follow-up research directions including goal selection, bias correction, and multi-step returns.

## Practical use

Provides environments, interfaces, and relabeling ideas for goal-conditioned RL; the suggestions can inform experiments on sparse rewards and sample efficiency.

## Evidence and limitations

Main comparisons come from simulated tasks; although models trained in these environments were reportedly used on a physical robot, detailed real-robot validation is not described. HER's goal substitution introduces distribution bias, was at the time mainly suited to off-policy algorithms, and the follow-up directions remain suggestions.

[Source](https://openai.com/index/ingredients-for-robotics-research)
