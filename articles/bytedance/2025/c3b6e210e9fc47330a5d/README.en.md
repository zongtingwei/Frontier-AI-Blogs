# GR-3 Technical Report: A Generalist Robot Manipulation Policy Based on Vision-Language-Action Models

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/9c3e23f9ca44d0d3139f950470523130b63493562cc86508704513078a03f30f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-07-23

ByteDance Seed's GR-3 is a 4B-parameter end-to-end vision-language-action model built on Qwen2.5-VL-3B-Instruct and an action diffusion transformer (DiT) with flow matching for action chunk prediction, controlling the dual-arm mobile robot ByteMini (22 DoF). Training combines co-training with web-scale vision-language data for zero-shot generalization, human trajectories collected via VR devices (PICO 4 Ultra Enterprise, ~450 trajectories/hour vs ~250 via teleoperation) for few-shot adaptation, and task-state auxiliary supervision (Ongoing/Terminated/Invalid) plus RMSNorm in the DiT for instruction following. On three real-world tasks—generalizable pick-and-place, long-horizon table bussing, and cloth hanging—it improved unseen-instruction success from π0's 40% to 77.1%, unseen objects from 40% to 57.8%, reached 86.7% on unseen objects with just 10 human trajectories per object, 97.5% table bussing in the IF setting (π0: 53.8%), and 86.7% progress on Basic cloth hanging.

## Practical use

Useful for understanding VLA architecture choices (mixture-of-transformers, KV cache reuse, AdaLN timestep injection), multi-source data co-training recipes, few-shot transfer from human trajectories, instruction-following techniques, and dual-arm mobile robot hardware and control details; the ablations (RMSNorm, task states, co-training) serve as design references.

## Evidence and limitations

All results are self-reported real-world evaluations on specific ByteMini hardware with an in-house dataset; the π0 baseline was fine-tuned on the same task data, and there is no unified third-party evaluation. The model still errs on unseen instructions involving new concepts or objects, struggles to grasp unseen object shapes, and its imitation learning can get stuck in out-of-distribution states without recovering from failures.

[Source](https://arxiv.org/pdf/2507.15493)
