# Decoupled DiLoCo：面向高可用分布式预训练的解耦异步训练框架技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/148f68931c3baaa79a3f3bd69c3e2fe3a2168051b4f08024708b4f69568d5ee1.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

Google DeepMind 与 Google Research 团队在报告中提出 Decoupled DiLoCo，将传统 SPMD 紧耦合预训练拆解为多个独立异步 learner，各 learner 用内层优化器（如 AdamW）本地训练，并由运行在 CPU 上的中央 synchronizer 以最小法定人数（quorum K）、自适应宽限窗口和按 token 加权的动态合并来异步聚合参数片段，外层优化采用带 Nesterov 动量的 SGD 及提出的 Radial-Directional Averaging（RDA）。报告通过离散事件模拟（合成事件带）做混沌工程测试，在每芯片 MTBI 为 1 年、模拟芯片数最高 240 万的场景下，M=16 learner 的 goodput 可达 86%，而弹性数据并行仅 40%；实际 ML 实验基于 Gemma 4 定制模型（dense 2B/5B/9B 及 MoE 2.8B/3.8B），采用 P=24 片段、H=24 步同步间隔、τ=2 步重叠、贪心装箱的均衡张量分片。结果表明 Decoupled DiLoCo 在文本与视觉评测上与数据并行基线基本持平，且不损害后期 post-training 表现，还支持机会性算力搜集与 TPUv5e/TPUv5p 异构混合训练。

### 用途

适合分布式训练系统工程师了解如何用最小 quorum、token 加权合并、自适应宽限窗口和均衡张量分片把故障影响半径限制在单个 learner 内；报告还给出带宽需求分析（int4 压缩下低两个数量级）、确定性重放（event tape）、Chandy-Lamport 一致性检查点和 learner 恢复协议等可复用的系统设计细节。

### 证据与限制

大规模 goodput 数字（如 240 万芯片）来自离散事件模拟，物理部署规模约为千级芯片并按比例缩放 batch；ML 结果基于 Gemma 定制模型、最高 9B 参数和特定 token 预算，M=16 在小 token 预算下略有性能退化；报告由 Google 团队自报，post-training 采用轻量 Gemma 4 配方，结果不必然推广到其他模型或更大规模。

[原文](https://arxiv.org/pdf/2604.21428v1)
