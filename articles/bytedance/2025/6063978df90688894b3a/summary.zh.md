---
article_id: 6063978df90688894b3a
source_content_hash: 4612f1314f837a01e713cb29e4d0c5b724a7d9830cfd29f2027a5677055683f6
generated_at: '2026-11-16T13:05:19+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4612f1314f837a01e713
source_anchor: By leveraging fine-grained computation-communication overlapping, COMET
  achieves up to 1.96× speedup per layer
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:18+00:00'
  source_content_hash: 4612f1314f837a01e713cb29e4d0c5b724a7d9830cfd29f2027a5677055683f6
  reading_scope: full_text
---

# COMET：MoE通信优化系统开源与大规模部署

Doubao（Seed）团队介绍COMET，通过共享张量分解与重排、计算通信细粒度重叠、线程块隔离和动态负载均衡，降低MoE分布式训练中的通信等待。博客报告单层最高1.96倍加速、端到端平均1.71倍效率提升，并称在8卡H800实验中使Mixtral-8x7B和Qwen2-MoE前向延迟降低31.8%至44.4%。

**阅读价值：**适合研究或实现支持TP、EP及混合并行的MoE训练系统，尤其可参考Token级通信与计算重叠、NVSHMEM/CUTLASS集成和可插拔部署方式。

**证据与限制：**加速数据来自特定模型、硬件、输入和并行配置；生产集群节省GPU小时是团队自报，不能直接外推到其他环境。开源代码的实际兼容性和性能需自行验证。

[原文](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
