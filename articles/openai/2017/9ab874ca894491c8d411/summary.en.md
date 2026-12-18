---
article_id: 9ab874ca894491c8d411
source_content_hash: bbaf3daba59046d36d554538b9b2d1992bd2258229360e5b7e34792e3b07c6e8
source_summary_hash: 0a611f93adfa10fe702d061a71d0912363a56083cf698bcb3058ecb9ea569311
generated_at: '2026-12-18T02:48:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: which perform comparably or better than state-of-the-art approaches
  while being much simpler to implement and tune
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:54+00:00'
  input_hash: 10f91ca6249750fd411b832b2127bcb881e8cf489389df293f105617a7d394eb
---

# Proximal Policy Optimization

This post announces OpenAI's release of Proximal Policy Optimization (PPO), a family of policy gradient reinforcement learning algorithms. According to OpenAI, PPO is simpler to implement and tune than ACER and TRPO while performing comparably or better, and the post introduces a new variant that replaces the KL penalty with a clipped-ratio objective function. At the time of writing, PPO had become OpenAI's default RL algorithm, and the release includes MPI-based parallel implementations of PPO and TRPO, a GPU-based PPO2 (roughly 3x faster on Atari), and an ACER implementation.

## Practical use

Helps readers understand PPO's design motivation, its trade-offs versus TRPO/ACER, and the functionality and appropriate use cases of the baselines codebase at the time (PPO, PPO2, ACER, TRPO), plus Roboschool pretrained policies.

## Evidence and limitations

The performance comparisons are OpenAI's own reported results, and the ~3x PPO2 speedup applies only to the Atari baseline implementations of that time. The claimed results for the new objective variant (best on continuous control, close to ACER on Atari) reflect testing at that time and do not represent the current state of the software.

[Source](https://openai.com/index/openai-baselines-ppo)
