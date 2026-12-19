---
article_id: 69dcd4141a73ff97c0fd
source_content_hash: 15c11ab96e61390d21611cedf32ef6266fc495c726f7948d9bc05074828cf809
source_summary_hash: 4b116fd088a774ac2270ea89f29970a50f360094d6c273faf9ad43b0133489e0
generated_at: '2026-12-19T06:35:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: endlessly generates progressively more difficult environments in simulation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:02+00:00'
  input_hash: b7d0fa000eba15b80a43847865d2ab4bd6f903399a89e357426fb5697be79650
---

# Solving Rubik's Cube with a robot hand

The blog describes OpenAI's work, started in May 2017, training a humanoid robot hand to solve a Rubik's Cube. The neural network was trained entirely in simulation with reinforcement learning, using the Kociemba algorithm to choose solution moves, and introduces Automatic Domain Randomization (ADR), which automatically expands the range of randomization as network performance improves, enabling sim-to-real transfer. At the time, the system solved the cube 60% of the time on easier scrambles requiring 15 rotations and only 20% on the hardest 26-rotation scrambles; it still completed most flips and face rotations under untrained perturbations (poking with a giraffe plush, memory resets, damaged joints), though below peak performance. The authors also observed emergent meta-learning via memory visualization and tested several prototypes from a Locked cube to a normal cube.

## Practical use

Readers can learn ADR's concrete training pipeline (starting from a single non-random environment and increasing randomization by performance thresholds), comparisons of automatic versus manual domain randomization on cube flips, and the sim-to-real experimental design and limits—useful for research on robot manipulation and sim-to-real methods.

## Evidence and limitations

Success rates are official figures reported in the blog at the time, with only 20% success on the hardest scrambles; failure probabilities, meta-learning, and other experiments were measured over 10,000 trials in simulation. Conclusions rest on the official paper (arXiv:1910.07113); the hardware was a 15-year-old robot hand, with no evidence of generalization beyond this task.

[Source](https://openai.com/index/solving-rubiks-cube)
