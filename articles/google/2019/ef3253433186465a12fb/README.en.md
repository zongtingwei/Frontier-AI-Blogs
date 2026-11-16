# TF-Replicator: Distributed Machine Learning for Researchers — Technical Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/8db1cb4e777e389f0570e74c54e97ec708cd91af3bb4a1f5f66bf80996e135a2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-02-01

The report describes TF-Replicator, a DeepMind-built distributed machine learning abstraction layer on top of TensorFlow. Users define only an input_fn and step_fn for single-replica computation, and built-in Replicator implementations (NonReplicator, MultiGpuReplicator, MultiWorkerReplicator, MultiWorkerAsyncReplicator, TpuReplicator) deploy the model to different cluster architectures, supporting synchronous or asynchronous training, combinations of data and model parallelism, and cross-replica primitives such as all reduce, all sum, and all gather. Three case studies demonstrate scalability: (1) weak-scaling ResNet-50 on ImageNet reached ~75.6-76.5% Top-1 accuracy (published value 75.3%) in 182 minutes on 64 GPUs and 28 minutes on 32 TPUv2; (2) training class-conditional SN-GAN on 128x128 ImageNet, raising batch size from 64 to 512 improved Inception Score by ~50% relative, with cross-replica BatchNorm adding another 5-10%; (3) a D4PG reinforcement learning agent trained from pixels on DeepMind Control Suite under weak scaling (fixed total batch 256, 32 actor processes, replay buffer as an out-of-graph memcached-style key-value store), where one TPUv2 device matched 8 NVLink-connected V100s. The programming model was planned for open-source release as part of TensorFlow 2.0.

## Practical use

Helps readers understand replication patterns in distributed TensorFlow around 2019 (in-graph vs. between-graph) and their limitations, and how a single-machine-style code interface can hide differences between data/model parallelism and GPU/TPU clusters. The scaling data for the ImageNet, SN-GAN, and D4PG benchmarks serve as reference points for designing distributed training systems.

## Evidence and limitations

Results are author-reported benchmarks based on hardware available at publication (V100 GPUs, TPUv2) and DeepMind's internal cluster environment. The RL case covers only continuous-control tasks in Control Suite with a fixed batch of 256 under weak scaling; the report does not cover how this API actually landed in later TensorFlow versions, and the D4PG implementation differs from the original published version (e.g., out-of-graph replay buffer), so results are not directly comparable to the original paper.

[Source](https://arxiv.org/pdf/1902.00465)
