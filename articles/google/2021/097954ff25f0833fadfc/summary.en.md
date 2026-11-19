---
article_id: 097954ff25f0833fadfc
source_content_hash: 93fb518dbe4289995ceda15b8cb59ad5d005aa9af6e750450e736074d248528f
source_summary_hash: e21cc3391c89cb16e51a9566f5e41b9cd9ca5b8cfca8d1ff98c71319b7fd5dc5
generated_at: '2026-11-19T05:33:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Is Curiosity All You Need? On the Utility of
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:18+00:00'
  input_hash: 03b48d2761385c280de3b4bc3db988a22c09a5828661ac814576d6ea83657165
---

# Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration (SelMo Technical Report)

SelMo is an off-policy, curiosity-driven (forward-model prediction error as reward) self-motivated exploration method with two independent learning loops: a two-layer-MLP world model that annotates curiosity rewards via tanh-scaled prediction error, and an MPO policy optimized on FIFO replay. Experiments in two simulated continuous-control domains—9-DoF JACO arm manipulation (72-dim observations, red/blue cubes) and 20-DoF OP3 humanoid locomotion (49-dim observations), each trained 100K episodes with a single actor—show that curiosity alone sustainably elicits interpretable diverse behaviors (grasping, lifting, cube balancing, two-arm swinging gait, safe backward jump, safe sitting) that appear and vanish as the objective drifts. In downstream transfer on JACO's lift_red task, using 5 randomly selected SelMo policy snapshots (saved every 100 episodes) as fixed auxiliary skills within the RHPO hierarchical framework, snapshots from 10K–30K episodes (mid/late phase) yielded gains comparable to the SAC-X baseline with hand-designed auxiliary rewards.

## Practical use

Shows that beyond serving as task reward or pretraining, curiosity exploration's emergent behaviors can be retained via simple policy snapshots as auxiliary skills for downstream hierarchical RL; the off-policy curiosity implementation and snapshot-reuse baseline are reusable, and the appendix provides full state/action spaces and hyperparameters for both environments to aid reproduction.

## Evidence and limitations

All results are simulation-only (JACO and OP3), with no real-robot experiments; behavior emergence is partly assessed via visual observation and single-seed timelines; snapshots are randomly sampled from early/mid/late intervals, and automatic identification and retention of useful skills remains an open problem.

[Source](https://arxiv.org/pdf/2109.08603)
