---
article_id: b4e88780cf3a2da74e1e
source_content_hash: c96ddd4e0c6e3c5dc5a1a21e0c4613214f73d2c0023a3b57df0530010d897a3a
source_summary_hash: aabecab989917d37183ae0c5d6a5f5b981d8c59c920ff432c4ea3c3547829267
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We then fine-tune the master policy on the obstacle course task.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 5d96bff6681e84b4677ec018f10c2a094a1f522de858428b20f94ed94e4fd828
---

# Meta Learning Shared Hierarchies: Faster Adaptation Through Reusable Subpolicies

The report proposes Meta Learning Shared Hierarchies (MLSH), representing cross-task knowledge as low-level subpolicies that each run for several time steps and are selected less frequently by a task-specific master policy; the objective is cumulative reward over the entire adaptation process on a new task, with training repeatedly sampling tasks and resetting the master policy, warming it up with subpolicies fixed, then jointly updating both levels, while testing freezes the lower level and trains only the master. PPO experiments in 2D movement, four-room navigation, and MuJoCo physics environments compare shared-policy, from-scratch, and no-warm-up baselines, finding movement skills toward different targets, directional quadruped skills, and humanoid walking and crawling skills; time-scale ablations show that sustained subpolicy execution is critical to performance. On an unseen combined walking–crawling task, reported returns were 14333 for MLSH transfer, 6055 for shared-policy transfer, and −643 for a single policy, with transfer benefits also observed on a sparse-reward obstacle task; however, the latter periodically resets robot joints to prevent falls, and the algorithm optimizes an approximate objective while assuming warm-up brings the master policy close to optimality, supporting transfer in specific simulations rather than real-robot reliability or universal optimality.

## Practical use

The work provides a hierarchical policy design and training reference for repeatedly learning related control tasks: fixed reusable skills and a newly learned skill-selection policy shorten the high-level decision horizon. Adaptation curves on new tasks help test whether shared skills actually reduce interaction requirements.

## Evidence and limitations

The supplied version is marked as under review at ICLR 2018, its experiments are simulations, and the method does not directly optimize the full meta-learning objective and depends on choices such as warm-up and joint-update durations. The report avoids a direct comparison with Option Critic because it and MLSH use different underlying learning algorithms, while manual joint resets in the obstacle task further limit generalization.

[Source](https://arxiv.org/pdf/1710.09767)
