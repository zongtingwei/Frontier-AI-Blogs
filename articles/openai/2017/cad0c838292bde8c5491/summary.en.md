---
article_id: cad0c838292bde8c5491
source_content_hash: 5811cb7aaf3e456a95214113a2add17424df36500d8e283ea94a4af9d7c1f3ed
source_summary_hash: 6235586b9ba594c4404178ed279d67919187c662f35d37d78ab9885ca5ae5cd2
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: conditioning on the entire demonstration starts to outperform conditioning
  on the
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: fb52495de8e5ce43778806fe05914839eecd6983630811e04f7474a9fc0ba70d
---

# One-Shot Imitation Learning: Generalizing to New Tasks Through Attention

The report proposes a one-shot imitation-learning framework that pairs two demonstrations of the same task during training and predicts actions from one demonstration and the current observation in the other; at test time, the policy receives one successful demonstration of a new task and attempts it under different initial conditions, using demonstration, context, and manipulation modules with temporal and inter-block attention for variable-length inputs and randomly dropping 95% of demonstration time steps to reduce computation. Block-stacking experiments include 140 training tasks and 43 test tasks involving 2–10 blocks, with 1000 scripted trajectories collected per training task and evaluation using unseen demonstrations across 100 configurations per task; the main results ensemble action distributions from 10 downsampled versions of a demonstration. Behavioral cloning trained on noisy trajectories performed similarly to DAGGER, and full trajectories generally outperformed final-state-only conditioning on more complex tasks—for example, DAGGER achieved 50.6% success on six-stage test tasks versus 35.9% with final-state conditioning—but on eight-stage tasks DAGGER and behavioral cloning reached only 18.0% and 24.0%, with most failures involving unrecoverable manipulation errors, leaving general robotic capability unestablished.

## Practical use

The work provides a reusable demonstration-pairing scheme, attention architecture for variable numbers of objects, and a generalization evaluation organized by task complexity for demonstration-conditioned policies. Comparisons among full trajectories, stage snapshots, and final states help assess whether intermediate information justifies its additional computational cost.

## Evidence and limitations

The main evidence uses structured block positions and gripper states as inputs, while image demonstrations and broader task distributions remain future work; one-shot refers to test-time conditioning, and training still requires many demonstrations. The snapshot baseline additionally receives stage boundaries, full trajectories are not best at every difficulty level, and single-stage evaluations in training curves do not establish generalization to complete tasks.

[Source](https://arxiv.org/pdf/1703.07326)
