# Google TPU与GPU的MLPerf Training v6.1训练基准结果

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

官方报告Google Cloud在MLPerf Training v6.1中提交10项结果，覆盖第七代Ironwood TPU、NVIDIA Grace Blackwell GPU、前沿预训练及首个智能体强化学习基准。8,192块Ironwood在1.70分钟达到预训练目标质量，扩展至4,096芯片时效率为96%；640块Ironwood在18.02分钟达到编程目标准确率，成绩0.765高于0.69目标，训练芯片等待时间低于3%。另有256块GB300在31.96分钟达到预训练目标质量，并提交五项A4X/A4X Max智能体强化学习结果。

### 用途

为比较AI Hypercomputer架构下不同芯片、训练规模和任务的达标时间、扩展效率及训练等待时间提供具体基准参考。

### 证据与限制

结果仅对应MLPerf Training v6.1指定模型、目标质量或准确率及当时配置，不能直接代表其他模型、生产负载、成本或普遍性能；文章未提供独立复测。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus)
