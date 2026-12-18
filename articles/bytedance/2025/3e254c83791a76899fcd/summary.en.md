---
article_id: 3e254c83791a76899fcd
source_content_hash: 4969dec8ed37ee2dfbdcd64c45299de96427a588f01a50dd673c837289c830eb
source_summary_hash: 0568fae14bd7a9a9cbfaa7acde7522fdaf0fb2ae020134d2933c385e22d3b760
generated_at: '2026-12-18T01:53:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Thousands of systematic experiments show that GR-3 outperforms the
  state-of-the-art baseline VLA model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:53:45+00:00'
  input_hash: dbf3d3c7f553b164addafbe9ec61e9db098680a81f9c996cdc4c9a6b7840e8e8
---

# GR-3 generalist robot model and ByteMini experimental results

ByteDance Seed released GR-3, a 4B vision-language-action model using MoT and a flow-matching-based DiT, trained on robot teleoperation trajectories, VR human trajectories, and public vision-language data, alongside the 22-DoF ByteMini robot. Across official pick-and-place tests covering 99 objects and 861 experiments, GR-3 achieved a 96.3% basic success rate and exceeded π0 by 17.8% on unseen objects; only 10 VR trajectories per object raised success from below 60% to above 80%. Average progress exceeded 95% for table bussing and reached 86.7% for cloth hanging.

## Practical use

Its architecture, three-source co-training, and data-efficient human-trajectory fine-tuning provide experimental references for generalist manipulation, long-horizon tasks, and bi-manual deformable-object research.

## Evidence and limitations

The results came from official experiments on specific tasks and baselines and do not establish performance across general household settings. The team acknowledged errors on unseen instructions involving new concepts or objects, difficulty grasping unseen shapes, and possible failure in out-of-distribution surprises; scaling data and parameters and adding reinforcement learning remained future plans.

[Source](https://seed.bytedance.com/en/blog/gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
