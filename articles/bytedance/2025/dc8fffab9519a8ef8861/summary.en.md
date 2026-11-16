---
article_id: dc8fffab9519a8ef8861
source_content_hash: 07b9532a80620794acc2551dded5dfa7612099d3de53b86b0bdea25fc7a263ce
source_summary_hash: b927ef478f14521004621134d7cbc8873a6648e7b225eaec5108fcaa07e464ba
generated_at: '2026-11-16T08:45:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: approximately 150 episodes of real-world closed-loop exploration and
  refinement
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:49:01+00:00'
  input_hash: 80383674c8bf2a487ef7d323f068b375258960742dc5f764d8a99debea90a84c
---

# GR-RL: A Breakthrough in Dexterous Manipulation, Achieving the First Real-Robot Shoe Lacing with Reinforcement Learning

ByteDance's Seed team introduces GR-RL, a framework for long-horizon, high-precision dexterous manipulation that completes shoe lacing on a real robot. The method has three stages: offline RL with counterfactual negative-sample labeling of teleoperated trajectories via a critic model to filter low-quality segments; data augmentation using bimanual mirror symmetry; and online exploration via a 51.5M-parameter noise predictor in latent space with dual-buffer policy fine-tuning of a flow model policy. The team reports success rates of 61.6% after data filtering, 72.7% after mirror augmentation, and 83.3% after roughly 150 rounds of real-robot online RL, with emergent behaviors like automatic retries and scene adjustments.

## Practical use

Shows a concrete training recipe for VLA models on deformable-object, millimeter-precision, long-horizon tasks, with engineering details on negative-sample construction, mirror augmentation, latent-space exploration, and dual-buffer online RL that can be referenced for reproduction or transfer to similar manipulation tasks.

## Evidence and limitations

Success rates come from company-reported real-robot experiments in a blog post, limited to the shoe-lacing task on the ByteMini-v2 platform; no independent evaluation of cross-task generalization or other environments is provided.

[Source](https://seed.bytedance.com/en/blog/gr-rl-a-breakthrough-in-dexterous-manipulation-achieving-the-first-real-robot-shoe-lacing-with-reinforcement-learning)
