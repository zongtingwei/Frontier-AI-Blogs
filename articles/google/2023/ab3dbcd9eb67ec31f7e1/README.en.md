# RT-Trajectory: Conditioning Robot Policies on Rough Trajectory Sketches for New-Task Generalization

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/b2b00e9a23ac2ec401eba606e90b3f5009064c51e26b58cdc8b53d1e658363b9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-11-06

RT-Trajectory uses 2D rough trajectory sketches as policy conditioning inputs: hindsight trajectory labels are automatically extracted from demonstration data by projecting end-effector positions into the camera view, with temporal color encoding, height encoding (2.5D), and gripper pick-place interaction marks; a Transformer policy similar to RT-1 is trained via behavior cloning. At inference, sketches can come from human drawing, egocentric human demonstration videos, LLM code generation (Code as Policies), or image generation models. Trained on RT-1 demonstration data (~73K real-robot demos, 542 seen tasks) on the Everyday Robots mobile manipulation platform, RT-Trajectory (2.5D) achieved 67% total success and (2D) 50% across 64 trials on 7 unseen skills, far above language-conditioned RT-1 (16.7%), RT-2 (11.1%), and goal-image-conditioned RT-1-Goal (26%). Discrete Fréchet distance analysis of trajectories shows new tasks require both interpolation of existing motions and generalization to entirely new motions.

## Practical use

Useful for understanding design trade-offs in robot policy conditioning representations: trajectory sketches balance expressiveness and usability, can be auto-extracted from existing demos, and support multiple inference-time sources. Directly relevant to research on novel-task generalization, visual prompt engineering (altering policy behavior by redrawing trajectories rather than retraining), and experimental designs comparing language vs. goal-image conditioning.

## Evidence and limitations

Experiments assume a static robot base and camera, end-effector-only manipulation, and no full-body mobile manipulation; the policy follows trajectories as best it can but cannot enforce strict spatial constraints (e.g., avoiding fragile objects). Results come from a single robot platform with limited trials (4–12 scenes per skill, 64 total), and human-drawn sketches were curated via 'prompt engineering'—all research-grade evaluations, not general deployment performance.

[Source](https://arxiv.org/pdf/2311.01977)
