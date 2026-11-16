# Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a01a3807aac05cfeb1cf94f1d00e1094e91aaef3345a178665cc858c0435d0d8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-03-31

This technical report proposes training reusable locomotion skill modules for legged robots from human and animal MoCap data. The pipeline has four steps: retarget dog or human motion capture to the ANYmal B300 quadruped and OP3 humanoid; train imitation policies in MuJoCo with a hierarchical encoder-decoder (NPMP) framework, constraining latent actions with an AR(1) prior and KL regularization; freeze the low-level controller and train downstream task policies (steerable walking, ball dribbling) in its latent action space, with imitation-phase regularization β=0.3 and reuse-phase β=0.01; achieve zero-shot sim-to-real transfer via domain randomization and a learned actuator model. Zero-shot trajectory imitation on ANYmal achieved a maximum base deviation of 0.23m over a 30m path, with steerable walking and real-world dribbling successfully deployed; OP3 was validated mainly in simulation, with a notable sim-to-real gap. The reuse phase needs only a single task reward, with no extra gait shaping.

## Practical use

Demonstrates that low-level skill modules trained from MoCap data can replace complex reward engineering and serve as reusable components for multiple downstream tasks (imitation, steerable walking, object interaction), and provides full regularization coefficients, domain randomization parameters, and hyperparameter tables useful for hierarchical control and sim-to-real research in legged robots.

## Evidence and limitations

Results are as reported at the time: OP3's sim-to-real transfer quality is limited and its real-robot analysis incomplete; steerable walking did not learn foot-stuck reflexes, so the robot cannot move when its foot is caught; the MoCap dataset is small and mostly walking/turning, with high-speed command deviations attributable to insufficient running clips. The 'natural behavior' assessment is subjective, and there is no guarantee that biological motion is energy-optimal for a specific robot.

[Source](https://arxiv.org/pdf/2203.17138)
