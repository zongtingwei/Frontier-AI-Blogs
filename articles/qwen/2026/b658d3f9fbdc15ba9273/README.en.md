# Qwen-VLA: Unifying Vision-Language-Action Modeling across Tasks, Environments, and Robot Embodiments

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/f6aabca8b80fab2605050749cc2e2c4c02d888c11dce6729310f030072a82b0d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-02

Qwen-VLA is a unified embodied foundation model built on a Qwen3.5-4B vision-language backbone plus a ~1.15B DiT flow-matching action expert, unifying manipulation, navigation, egocentric human action, and trajectory prediction. It supports multiple robots via embodiment-aware prompt conditioning and a four-stage pipeline (T2A pretraining, CPT, SFT, and PPO RL only in SimplerEnv), with a pretraining mix of 74.2% robot manipulation trajectories including 10,000+ hours public real-robot data, 1,000+ hours proprietary, and 8M+ synthetic trajectories. Reported results include 97.9% on LIBERO, 73.7% on Simpler-WidowX, 86.1/87.2% on RoboTwin-Easy/Hard, VLN scores of R2R OSR 69.0% and RxR SR 59.6%, 76.9% average OOD success on real ALOHA, and 26.6% zero-shot on DOMINO dynamic manipulation versus PUMA's 17.2%.

## Practical use

Provides a complete technical recipe for unified VLA models: the unified action-trajectory representation and channel masking, embodiment prompt templates, four-stage training motivations, log-probability approximation for PPO on flow-matching policies, data ratios, and ablations on T2A data composition (~20% synthetic + 80% real), full-sequence prediction, Sigmoid-Normal timestep distribution, training length, cross-embodiment projection (Zero-Padding default), and state conditioning. Also shows vision-language co-training gains (+4.9 pp RoboCasa-GR1, +4.6 pp RoboTwin-2.0) and that RL gains are concentrated in the RL training environment.

## Evidence and limitations

Main results come from simulation benchmarks; real-robot validation is limited to the ALOHA platform with six task types. RL was run in a single simulated environment with small transfer gains, DOMINO is zero-shot with low absolute success (26.6%), and the authors note embodiment data remains small-scale, possible slight regressions on pure VL and navigation evaluations, and that long-horizon real-world deployment remains open. All figures are self-reported benchmark scores, not general physical-world performance.

[Source](https://arxiv.org/pdf/2605.30280)
