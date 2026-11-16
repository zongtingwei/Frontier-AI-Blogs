---
article_id: cad3e83151969cc6ee1c
source_content_hash: 2fa2a3a7e538d56e19603f824f4abe2920188a19b63363bdeb2c7260e3cfaab9
generated_at: '2026-11-16T11:12:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2fa2a3a7e538d56e1960
source_anchor: Decoupled DiLoCo continued the training process after the loss of entire
  learner units
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:36+00:00'
  source_content_hash: 2fa2a3a7e538d56e19603f824f4abe2920188a19b63363bdeb2c7260e3cfaab9
  reading_scope: full_text
---

# Decoupled DiLoCo实现低带宽、容错的分布式训练

Google DeepMind介绍的Decoupled DiLoCo基于Pathways与DiLoCo，把训练拆成异步通信的计算“岛屿”，故障单元可退出并在恢复后重新接入。官方称，Gemma 4实测在故障下提高集群可用性且基准性能不变；120亿参数模型跨美国四个区域以2–5 Gbps训练，比传统同步方法快逾20倍，并支持混用TPU v6e与v5p。

**阅读价值：**为跨地域数据中心利用闲置或异构算力、降低广域网带宽需求以及隔离硬件故障提供了具体架构和实验参考。

**证据与限制：**带宽和故障扩展图基于模拟训练，其他结果来自特定模型与基础设施的官方测试；尚不能据此推断任意模型、网络或硬件组合都能获得同等收益。

[原文](https://deepmind.google/blog/decoupled-diloco)
