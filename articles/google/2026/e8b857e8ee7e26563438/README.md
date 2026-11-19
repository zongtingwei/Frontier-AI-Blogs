# Google Cloud 发布 TPU 与 GPU 的 MLPerf Training v6.1 训练性能基准结果

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

Google Cloud 在 MLPerf Training v6.1 中提交了 10 项结果，覆盖第七代 Ironwood TPU、NVIDIA Blackwell 与 Blackwell Ultra GPU，包括首次加入的智能体强化学习（agentic RL）基准。博客介绍：8,192 片 Ironwood TPU 用 1.70 分钟达到预训练目标质量，4,096 片时扩展效率为 96%；640 片 Ironwood TPU 在 18.02 分钟达到编程基准目标精度（0.765，目标为 0.69）；256 片 Blackwell Ultra GPU 的 A4X Max Instances 用 31.96 分钟完成预训练基准。

### 用途

可用于对比 Google Cloud 各代加速器在大规模预训练和智能体 RL 训练上的官方自报性能数据，并了解其 AI Hypercomputer 架构下芯片、网络与软件协同设计的扩展效率表现。

### 证据与限制

结果为厂商自行提交的 MLPerf 基准数据，指向特定基准配置（如固定目标模型与质量指标），不代表所有工作负载的通用性能；效率与加速数字为 Google 官方报告，需以 MLCommons 公布的完整结果为准。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus)
