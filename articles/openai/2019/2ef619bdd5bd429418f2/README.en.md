# OpenAI Technical Report: Solving Rubik's Cube with a Robot Hand via Automatic Domain Randomization (ADR)

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2a6fe43013ddc8d148b0cdebc8468dfe83d11319ed626a1aeaa79b510e2ed48c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-10-17

OpenAI used a single Shadow Dexterous Hand to solve Rubik's Cube and perform block reorientation on real hardware, with all training data from simulation (MuJoCo physics plus ORRB rendering). The core method is Automatic Domain Randomization (ADR), which automatically expands the randomized environment distribution based on model performance; the policy is PPO with an LSTM, and the vision state estimator is a ResNet50 over three camera images. The cube simulation model has 66 degrees of freedom; training used 64 V100 GPUs and 920 32-core workers, accumulating roughly 13,000 years of experience. As ADR entropy rose from -0.881 to 0.393 npd, real-robot average successes on the block task rose from 1.4 to 32.0; the best cube policy averaged 26.8 completions on a fixed fair scramble set (43 successes total over 26 face rotations + 17 flips), with 60% success on 50% of sequences and 20% on full sequences. Perturbation experiments (LSTM state resets, dynamics resampling, broken joints) and predicting latent parameters like cube size and gravity from LSTM states (some above 80% accuracy) support the authors' claim of emergent test-time meta-learning.

## Practical use

Useful for understanding curriculum-style automatic domain randomization for sim2real transfer: ADR pseudocode, a randomization parameter list (physics, latency, observation noise, rendering, etc.), distributed implementation, and a vision decomposition scheme (active axis / mod pi/2 angles / top-face angle) are reusable in manipulation research; ablation data (real-robot pose error of 128.83 degrees without DR vs 7.81 degrees with the full model) supports arguments for domain randomization's necessity.

## Evidence and limitations

Results are from the 2019 Shadow Hand platform with only 10 real-robot trials per evaluation, so samples are limited; most experiments used a modified Giiker sensor cube to read face angles, while the pure-vision approach had 0% success and relied on removing the center sticker to break symmetry. The solve sequence came from a Kociemba solver (the report only addresses perception and control); the meta-learning claim is emergent simulation evidence plus author interpretation, not generalizable to other robots or tasks, and the authors note the cube dynamics were not precisely calibrated, relying on ADR to close the gap.

[Source](https://arxiv.org/pdf/1910.07113)
