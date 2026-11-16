---
article_id: 1ef22bc90633df9c01c4
source_content_hash: 837da410bbe3445f3305654e1c244235519cde297ff83b49f06fc64a6ac24faa
source_summary_hash: c2c8232da2f60474c9d1e92083ec3998e3aafc49905291d6e340a807fb6b44e9
generated_at: '2026-11-16T11:11:51+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: even this simple setup for skill-reuse already speeds up the learning
  progress of the downstream task
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:51+00:00'
  input_hash: 5763898b7b96a1f6f9ab2daf042d4f01806ca38f56ca666901eb649ba35ee304
---

# SelMo Uses Emergent Behaviors from Curious Exploration for Skill Reuse

SelMo trains a world model off-policy, assigns curiosity rewards based on next-observation prediction error, and updates its policy with MPO. Optimizing curiosity alone led the six-DoF JACO arm to pick up and move cubes, and the 20-DoF OP3 humanoid to stand, balance on one foot, and sit safely, although later policies overwrote earlier behaviors. An experiment retained five random JACO exploration snapshots as auxiliary skills, accelerating learning of “lift the red cube” comparably to a hand-designed reward curriculum.

## Practical use

The study informs skill discovery without task rewards and the preservation of transient exploratory behaviors as pretrained auxiliary skills for hierarchical reinforcement learning.

## Evidence and limitations

Results cover only two simulated continuous-control domains and one JACO downstream task. Reusing random snapshots does not solve automatic identification and retention of useful skills, nor establish effectiveness on real robots or across broad tasks.

[Source](https://deepmind.google/blog/is-curiosity-all-you-need-on-the-utility-of-emergent-behaviours-from-curious-exploration)
