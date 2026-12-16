---
article_id: 80ca6493133c4f56a8ae
source_content_hash: 7573138874a7f1068f1a32665aff7bc18be007053a76907918dcff94c20df1a7
generated_at: '2026-12-16T04:23:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7573138874a7f1068f1a
source_anchor: Comet achieves 1.96× speedup in a single MoE layer and 1.71× speedup
  in the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:52+00:00'
  source_content_hash: 7573138874a7f1068f1a32665aff7bc18be007053a76907918dcff94c20df1a7
  reading_scope: full_text
---

# Comet：面向 MoE 的细粒度计算-通信重叠系统技术报告

该报告来自 ByteDance Seed 与上海交通大学，提出 MoE 执行系统 Comet，解决分布式 MoE 中通信开销大的问题——在 8 张 H800 上用 Megatron-LM 测得热门 MoE 模型前向中设备间通信平均占总执行时间的 47%。现有粗粒度流水线重叠存在两方面低效：token 级通信与 tile 级 GEMM 计算的粒度不匹配，以及动态路由导致通信与计算负载不均衡。Comet 的两项核心设计为：1）基于共享张量（shared tensor）的依赖消解，将通信与计算间的共享张量沿 M 或 N 维分解并重排计算序列（如按源 rank 排序 token、按列执行 GroupGEMM），实现细粒度重叠；2）自适应工作负载分配，通过线程块特化在融合 kernel 内隔离通信与计算，并依据预先剖析的元数据动态选择计算与通信线程块的最优划分比例。实现约 12k 行 C++/CUDA 与 2k 行 Python，集成于 Megatron-LM，使用 NVSHMEM 做细粒度通信，采用 CUTLASS 生成 GEMM kernel。评测在 H800 与 L20 集群上进行，模型包括 Mixtral-8x7B、Qwen2-MoE、Phi-3.5-MoE，覆盖多种并行策略与输入长度：单层 MoE 加速 1.96 倍（单层实验中对基线加速 1.28–2.37 倍），端到端平均加速 1.71 倍，相比 Megatron-Cutlass、Megatron-TE、FasterMoE、Tutel 端到端延迟分别降低 34.1%、42.6%、44.4%、31.8%；平均隐藏 86.5% 的通信延迟（FasterMoE 和 Tutel 分别为 29.2% 和 68.6%）。报告称 Comet 已部署于万卡规模生产集群用于 MoE 训练与推理，节省数百万 GPU 小时，并计划开源。

**阅读价值：**可用于了解 MoE 分布式执行中计算-通信重叠的系统设计思路：共享张量分解与重排的依赖分析方法、融合 kernel 内线程块分配的自适应调优，以及在 Megatron-LM 上的工程实现细节（NVSHMEM、CUTLASS、预编译 kernel 与元数据选型）。其端到端与单层加速数据可作为 MoE 系统优化的对比基准。

**证据与限制：**结果基于特定测试环境（8 卡 H800 NVLink 集群、CUDA 12.3、NVSHMEM 2.11，以及带宽较低的 8 卡 L20 PCIe 集群）和三个开源 MoE 模型，其他硬件、拓扑、模型或更大规模下的收益未在该报告中验证。生产环境节省 GPU 小时为作者自报，报告未给出独立核实数据；通信缓冲区大小随 M×N 增长，内存开销需按配置评估。

[原文](https://arxiv.org/pdf/2502.19811)
