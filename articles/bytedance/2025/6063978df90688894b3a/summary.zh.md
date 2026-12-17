---
article_id: 6063978df90688894b3a
source_content_hash: 25eeef5b65763245c1934446247e5eaefeb0692f60ed986a3754266e14a582ff
generated_at: '2026-12-17T05:37:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 25eeef5b65763245c193
source_anchor: COMET is a communication optimization system for MoE models that enhances
  large-scale model training
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:34+00:00'
  source_content_hash: 25eeef5b65763245c1934446247e5eaefeb0692f60ed986a3754266e14a582ff
  reading_scope: full_text
---

# COMET 开源：MoE 计算与通信细粒度重叠优化

COMET 通过共享张量分解与计算重调度，将 MoE 计算和通信对齐到 Token 粒度，并以线程块隔离、动态负载均衡减少流水线空泡。官方报告其在8卡 H800 集群上将 Mixtral-8x7B、Qwen2-MoE 等端到端前向延迟降低31.8%至44.4%，单层平均加速1.28至2.37倍。核心 C++/CUDA 与 Python 代码当时已开源，支持 TP、EP 及混合并行，并可与 DualPipe、UltraMem 结合。

**阅读价值：**为大规模 MoE 训练的算子融合、NVSHMEM 通信、GPU 线程块资源分配及不同并行策略下的通信隐藏提供实现参考。

**证据与限制：**加速、节省数百万 GPU 小时及数万卡部署为团队报告，结果依赖模型、输入、并行策略与 NVLink/PCIe 等环境；MLSys 2025 评分5/5/5/4不是普遍生产收益保证。

[原文](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
