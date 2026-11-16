---
article_id: ab3dbcd9eb67ec31f7e1
source_content_hash: ed2b19205ff7bbccce19e817366185c99f2a3dad53200e4c68e4ccc28c2ea719
source_summary_hash: b0c3f25ae6b086a2cc83154b87e861e05fe631ccb078e0d7e6dfe94f6487425f
generated_at: '2026-11-16T15:50:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we propose a policy conditioning method using such rough trajectory
  sketches, which we call RT-
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: e4aeacdfaaa88d1a24e04802510c06658e26385176530212e24350961d828833
---

# RT-Trajectory: Conditioning Robot Policies on Rough Trajectory Sketches for New-Task Generalization

RT-Trajectory uses 2D rough trajectory sketches as policy conditioning inputs: hindsight trajectory labels are automatically extracted from demonstration data by projecting end-effector positions into the camera view, with temporal color encoding, height encoding (2.5D), and gripper pick-place interaction marks; a Transformer policy similar to RT-1 is trained via behavior cloning. At inference, sketches can come from human drawing, egocentric human demonstration videos, LLM code generation (Code as Policies), or image generation models. Trained on RT-1 demonstration data (~73K real-robot demos, 542 seen tasks) on the Everyday Robots mobile manipulation platform, RT-Trajectory (2.5D) achieved 67% total success and (2D) 50% across 64 trials on 7 unseen skills, far above language-conditioned RT-1 (16.7%), RT-2 (11.1%), and goal-image-conditioned RT-1-Goal (26%). Discrete Fréchet distance analysis of trajectories shows new tasks require both interpolation of existing motions and generalization to entirely new motions.

## Practical use

Useful for understanding design trade-offs in robot policy conditioning representations: trajectory sketches balance expressiveness and usability, can be auto-extracted from existing demos, and support multiple inference-time sources. Directly relevant to research on novel-task generalization, visual prompt engineering (altering policy behavior by redrawing trajectories rather than retraining), and experimental designs comparing language vs. goal-image conditioning.

## Evidence and limitations

Experiments assume a static robot base and camera, end-effector-only manipulation, and no full-body mobile manipulation; the policy follows trajectories as best it can but cannot enforce strict spatial constraints (e.g., avoiding fragile objects). Results come from a single robot platform with limited trials (4–12 scenes per skill, 64 total), and human-drawn sketches were curated via 'prompt engineering'—all research-grade evaluations, not general deployment performance.

[Source](https://arxiv.org/pdf/2311.01977)
