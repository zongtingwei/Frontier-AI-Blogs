# COMET 开源：MoE 计算与通信细粒度重叠优化

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-10

COMET 通过共享张量分解与计算重调度，将 MoE 计算和通信对齐到 Token 粒度，并以线程块隔离、动态负载均衡减少流水线空泡。官方报告其在8卡 H800 集群上将 Mixtral-8x7B、Qwen2-MoE 等端到端前向延迟降低31.8%至44.4%，单层平均加速1.28至2.37倍。核心 C++/CUDA 与 Python 代码当时已开源，支持 TP、EP 及混合并行，并可与 DualPipe、UltraMem 结合。

### 用途

为大规模 MoE 训练的算子融合、NVSHMEM 通信、GPU 线程块资源分配及不同并行策略下的通信隐藏提供实现参考。

### 证据与限制

加速、节省数百万 GPU 小时及数万卡部署为团队报告，结果依赖模型、输入、并行策略与 NVLink/PCIe 等环境；MLSys 2025 评分5/5/5/4不是普遍生产收益保证。

[原文](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
