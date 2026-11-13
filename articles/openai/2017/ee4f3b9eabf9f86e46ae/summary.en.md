---
article_id: ee4f3b9eabf9f86e46ae
source_content_hash: ef42d975a759af949cfe8d11e7a6845808fe90e364cbfc32d307a5ebfd6998fa
source_summary_hash: 29b0ca6a8395cc4a6c8932e118222ee56bf1c5cc57428a34249d33f603e33f5c
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: randomize the simulator to expose the model to a wide
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 6bb50fc83d990d8b73b53364267f858e939731ced6d9801feace03099661daef
---

# Transferring Simulated Vision Models to Real Robots through Domain Randomization

The report studies visual domain randomization by varying object positions, distractors, nonrealistic textures, lighting, and camera parameters in MuJoCo, then using a modified VGG-16 to regress object positions from a single RGB image and testing transfer without fine-tuning on real images; most experiments use ImageNet-pretrained weights, with random initialization also compared. Across 480 real images of eight geometric objects, the reported mean localization error is approximately 1.5 cm, with separate tests for single objects, distractors, and partial occlusion; ablations show substantial degradation with insufficient texture diversity or no training distractors, improvement from camera randomization, and performance approaching pretrained models when training from scratch with enough data. Combined with an existing motion planner, two relatively reliable detectors enable 38 successful grasps in 40 Fetch robot trials, while a separate can-target experiment succeeds in 9 of 10 trials; these results validate localization and a predefined grasping procedure in constrained tabletop settings requiring fixed table height, known target shapes and dimensions, and roughly matched camera viewpoints, rather than end-to-end transfer of a general manipulation policy.

## Practical use

The work provides a synthetic-data training reference for reducing robot-vision annotation needs, with ablations helping prioritize texture diversity and distractors. Its real-world localization and grasping experiments illustrate staged validation of perception transfer and its usefulness for manipulation.

## Evidence and limitations

Real-image tests use fixed camera positions, simulation fixes table height, and the task is effectively restricted to tabletop position estimation, without validating full pose estimation or arbitrary viewpoints. Real-world error exceeds the simulated 0.3–0.5 cm, some occluded categories have larger errors, and the small grasping trials use selected, relatively reliable detectors, so their success rates cannot be generalized to contact-intensive or higher-precision manipulation.

[Source](https://arxiv.org/pdf/1703.06907)
