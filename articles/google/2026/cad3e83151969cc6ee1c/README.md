# Decoupled DiLoCo实现低带宽、容错的分布式训练

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-23

Google DeepMind介绍的Decoupled DiLoCo基于Pathways与DiLoCo，把训练拆成异步通信的计算“岛屿”，故障单元可退出并在恢复后重新接入。官方称，Gemma 4实测在故障下提高集群可用性且基准性能不变；120亿参数模型跨美国四个区域以2–5 Gbps训练，比传统同步方法快逾20倍，并支持混用TPU v6e与v5p。

### 用途

为跨地域数据中心利用闲置或异构算力、降低广域网带宽需求以及隔离硬件故障提供了具体架构和实验参考。

### 证据与限制

带宽和故障扩展图基于模拟训练，其他结果来自特定模型与基础设施的官方测试；尚不能据此推断任意模型、网络或硬件组合都能获得同等收益。

[原文](https://deepmind.google/blog/decoupled-diloco)
