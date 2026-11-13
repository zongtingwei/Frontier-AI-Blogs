# Transferring Simulated Vision Models to Real Robots through Domain Randomization

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/3fc98c5f4cea050686d45858e647e1b704492121fdae80f8fcd5d560c107f11f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-03-20

The report studies visual domain randomization by varying object positions, distractors, nonrealistic textures, lighting, and camera parameters in MuJoCo, then using a modified VGG-16 to regress object positions from a single RGB image and testing transfer without fine-tuning on real images; most experiments use ImageNet-pretrained weights, with random initialization also compared. Across 480 real images of eight geometric objects, the reported mean localization error is approximately 1.5 cm, with separate tests for single objects, distractors, and partial occlusion; ablations show substantial degradation with insufficient texture diversity or no training distractors, improvement from camera randomization, and performance approaching pretrained models when training from scratch with enough data. Combined with an existing motion planner, two relatively reliable detectors enable 38 successful grasps in 40 Fetch robot trials, while a separate can-target experiment succeeds in 9 of 10 trials; these results validate localization and a predefined grasping procedure in constrained tabletop settings requiring fixed table height, known target shapes and dimensions, and roughly matched camera viewpoints, rather than end-to-end transfer of a general manipulation policy.

## Practical use

The work provides a synthetic-data training reference for reducing robot-vision annotation needs, with ablations helping prioritize texture diversity and distractors. Its real-world localization and grasping experiments illustrate staged validation of perception transfer and its usefulness for manipulation.

## Evidence and limitations

Real-image tests use fixed camera positions, simulation fixes table height, and the task is effectively restricted to tabletop position estimation, without validating full pose estimation or arbitrary viewpoints. Real-world error exceeds the simulated 0.3–0.5 cm, some occluded categories have larger errors, and the small grasping trials use selected, relatively reliable detectors, so their success rates cannot be generalized to contact-intensive or higher-precision manipulation.

[Source](https://arxiv.org/pdf/1703.06907)
