# COMET：MoE通信优化系统开源与大规模部署

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-10

Doubao（Seed）团队介绍COMET，通过共享张量分解与重排、计算通信细粒度重叠、线程块隔离和动态负载均衡，降低MoE分布式训练中的通信等待。博客报告单层最高1.96倍加速、端到端平均1.71倍效率提升，并称在8卡H800实验中使Mixtral-8x7B和Qwen2-MoE前向延迟降低31.8%至44.4%。

### 用途

适合研究或实现支持TP、EP及混合并行的MoE训练系统，尤其可参考Token级通信与计算重叠、NVSHMEM/CUTLASS集成和可插拔部署方式。

### 证据与限制

加速数据来自特定模型、硬件、输入和并行配置；生产集群节省GPU小时是团队自报，不能直接外推到其他环境。开源代码的实际兼容性和性能需自行验证。

[原文](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
