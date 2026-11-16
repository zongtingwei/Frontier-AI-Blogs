---
article_id: ef3253433186465a12fb
source_content_hash: da3cd4855a5bfa471b00c2ec9f2a8e931377f1411636f8ee2b8c0cc451f54024
source_summary_hash: 167a19c9bbf318fb3f7ae16c40d18d410ddac7623d559879b32b1e9ef2b23bd3
generated_at: '2026-11-16T15:50:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We describe TF-Replicator, a framework for distributed machine learning
  designed for DeepMind researchers and
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:42+00:00'
  input_hash: 922e617843a19c6f9833ba1102ea4854acf6bd6836beb8d0b1acdb1fbc7df2b0
---

# TF-Replicator: Distributed Machine Learning for Researchers — Technical Report

The report describes TF-Replicator, a DeepMind-built distributed machine learning abstraction layer on top of TensorFlow. Users define only an input_fn and step_fn for single-replica computation, and built-in Replicator implementations (NonReplicator, MultiGpuReplicator, MultiWorkerReplicator, MultiWorkerAsyncReplicator, TpuReplicator) deploy the model to different cluster architectures, supporting synchronous or asynchronous training, combinations of data and model parallelism, and cross-replica primitives such as all reduce, all sum, and all gather. Three case studies demonstrate scalability: (1) weak-scaling ResNet-50 on ImageNet reached ~75.6-76.5% Top-1 accuracy (published value 75.3%) in 182 minutes on 64 GPUs and 28 minutes on 32 TPUv2; (2) training class-conditional SN-GAN on 128x128 ImageNet, raising batch size from 64 to 512 improved Inception Score by ~50% relative, with cross-replica BatchNorm adding another 5-10%; (3) a D4PG reinforcement learning agent trained from pixels on DeepMind Control Suite under weak scaling (fixed total batch 256, 32 actor processes, replay buffer as an out-of-graph memcached-style key-value store), where one TPUv2 device matched 8 NVLink-connected V100s. The programming model was planned for open-source release as part of TensorFlow 2.0.

## Practical use

Helps readers understand replication patterns in distributed TensorFlow around 2019 (in-graph vs. between-graph) and their limitations, and how a single-machine-style code interface can hide differences between data/model parallelism and GPU/TPU clusters. The scaling data for the ImageNet, SN-GAN, and D4PG benchmarks serve as reference points for designing distributed training systems.

## Evidence and limitations

Results are author-reported benchmarks based on hardware available at publication (V100 GPUs, TPUv2) and DeepMind's internal cluster environment. The RL case covers only continuous-control tasks in Control Suite with a fixed batch of 256 under weak scaling; the report does not cover how this API actually landed in later TensorFlow versions, and the D4PG implementation differs from the original published version (e.g., out-of-graph replay buffer), so results are not directly comparable to the original paper.

[Source](https://arxiv.org/pdf/1902.00465)
