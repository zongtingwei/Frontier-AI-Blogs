---
article_id: 65f840ec66724f9f31db
source_content_hash: 99c73a89742c8ad8768ee2089cc3bc88d4bae705f299563695bdb40c4b788a5f
generated_at: '2026-11-16T15:48:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 99c73a89742c8ad8768e
source_anchor: PATHWAYS can achieve performance parity (∼ 100% accelerator utilization)
  with state-of-the-art systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:48+00:00'
  source_content_hash: 99c73a89742c8ad8768ee2089cc3bc88d4bae705f299563695bdb40c4b788a5f
  reading_scope: full_text
---

# Pathways：面向机器学习的异步分布式数据流系统技术报告

该报告提出Pathways，一个面向大规模加速器编排的单控制器分布式数据流系统。它采用分片数据流图和异步算子，通过Plaque协调跨主机通信，按岛（island）集中进行gang调度与资源管理，支持虚拟设备切片和跨TPU pod执行，可由JAX程序不加修改地作为后端接入。关键结果：在2048个TPU上运行SPMD计算时达到约100%加速器利用率，与多控制器JAX性能持平；16级流水线Transformer吞吐接近SPMD；3B模型跨4个通过数据中心网络连接的岛训练吞吐与单岛一致（131.4k tokens/s）；64B/136B模型跨两岛训练达到单岛约97%的吞吐；多租户测试中并发客户端程序可在毫秒级交错执行且无上下文切换开销。报告中资源管理器初期采用静态负载均衡的简单启发式，调度器当前按FIFO入队，数据依赖的向量化控制流支持留作未来工作。

**阅读价值：**可用于理解大规模ML训练系统的单控制器架构设计要点：异步并行派发、集中式gang调度、分片缓冲区抽象与虚拟设备资源管理；对设计分布式训练框架、研究流水线与稀疏计算的执行开销、或评估跨数据中心网络连接的加速器岛训练方案有具体参考数据。

**证据与限制：**评测基于Google TPU（v3等）及特定JAX/TF版本，GPU实验仅用Ray v1.3和PyTorch 1.8.1在p3.2xlarge VM上做微基准对比，硬件不同导致结果不可直接比较；性能结论主要来自微基准与有限的真实模型（T5系列、3B/64B/136B Transformer），数据依赖控制流和多租户高级策略（优先级、性能隔离等）尚未实现；Plaque为Google闭源系统，报告中说明用Ray等开源框架替代需额外工程才能达到相当性能。

[原文](https://arxiv.org/pdf/2203.12533)
