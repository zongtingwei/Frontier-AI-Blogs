---
article_id: c4b8d850e1aedb0bdfd5
source_content_hash: 162976a05d370338f2590d7aa479132b9d85ac5e16c248f7228c9c6e83cc1268
source_summary_hash: 1031b7a67760349bd5e5ae73926a86dfff1f0b1fdf9e27646cdf7dce8ba54db1
generated_at: '2026-11-16T11:05:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an agent has to learn to explore and master a set of basic skills first
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:55+00:00'
  input_hash: a8970723a366f05ef6162b791a4d43925b6e2f39686ed9a7973de9d5a9583d94
---

# Learning by playing: SAC-X trains robot control from scratch via scheduled auxiliary tasks

The blog introduces Scheduled Auxiliary Control (SAC-X): an agent first learns a set of internal auxiliary tasks that encourage exploration of its sensor space (activating touch sensors, sensing wrist force, maximising joint angles), while a scheduling module trained via meta-learning selects which intention to pursue, exploiting replay-based off-policy learning to benefit from incidental rewards. Evaluations show SAC-X solves stacking and 'tidying up' tasks from scratch in simulation and on a real robot arm, including learning pick-up and placing directly on the real arm without simulation pre-training.

## Practical use

Illustrates an approach to complex control under sparse rewards with minimal prior knowledge, and how auxiliary task design and intention scheduling improve data efficiency; useful reference for robot manipulation and RL research.

## Evidence and limitations

Results are limited to the simulated and lab robot tasks described (paper arXiv:1802.10567); claims of generality are the authors' outlook and are reference value, not broadly validated.

[Source](https://deepmind.google/blog/learning-by-playing)
