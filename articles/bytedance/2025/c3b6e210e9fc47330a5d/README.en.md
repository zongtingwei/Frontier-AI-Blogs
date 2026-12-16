# GR-3 Technical Report: A Vision-Language-Action Model for Bimanual Mobile Robots

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/fc42137b00da4b3bd839a51b01fb5b4219c624ebcc4d10375285f6b4bc16d536.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-23

ByteDance Seed's GR-3 is a 4B-parameter vision-language-action (VLA) model using a mixture-of-transformers architecture built on Qwen2.5-VL-3B-Instruct, with an action DiT that predicts action chunks via flow matching. Training combines robot trajectory imitation learning (with task-state auxiliary supervision forcing the action module to attend to language instructions), co-training with web-scale vision-language data, and fine-tuning on a small number of human trajectories collected via VR devices (~450 trajectories/hour vs ~250/hour for teleoperation). It runs on the 22-DoF bimanual mobile robot ByteMini with QDD joint actuators and spherical wrist design. In real-world experiments across three tasks, GR-3 achieved 77.1% and 57.8% success on unseen instructions and unseen objects in generalizable pick-and-place (vs 40% for baseline π0); with only 10 human trajectories per object, unseen-object success rose from 57.8% to 86.7%; the long-horizon table-bussing task reached 97.5% in the IF setting (π0: 53.8%); and clothes hanging averaged 86.7%, 83.9%, and 75.8% task progress in Basic, Position, and unseen-clothes settings. Ablations show RMSNorm in the DiT and task-state supervision contribute significantly to instruction-following ability.

## Practical use

Useful for understanding VLA architecture details (KV cache reuse, AdaLN timestep injection, RMSNorm for training stability), multi-source co-training recipes, invalid-instruction rejection mechanisms, and data collection efficiency comparisons between VR-captured human trajectories and teleoperation for few-shot cross-embodiment transfer—valuable for both robot policy learning research and engineering practice.

## Evidence and limitations

All results are self-reported real-robot experiments evaluated on specific tasks and object sets, with environment layouts controlled via pre-captured masks for comparability. GR-3 still errs on unseen instructions involving entirely new concepts, struggles to grasp unseen-shaped objects, and as an imitation learning method can get stuck in out-of-distribution states and fail to recover from failures. The report is dated September 23, 2025, and π0 comparisons use its official open-source implementation fine-tuned per task.

[Source](https://arxiv.org/pdf/2507.15493)
