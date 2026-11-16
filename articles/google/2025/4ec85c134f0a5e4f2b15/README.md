# Ironwood：谷歌第七代面向推理时代的TPU

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-09

博客介绍谷歌在Cloud Next 25发布的第七代TPU Ironwood，是首款专为推理设计的TPU。单个pod可扩展至9,216个液冷芯片，FP8总算力达42.5 Exaflops，单芯片峰值算力4,614 TFLOPs；每芯片192 GB HBM、7.37 TB/s内存带宽和1.2 TBps双向ICI带宽。每瓦性能为上一代Trillium的2倍，比2018年首款Cloud TPU节能近30倍，配合Pathways软件栈支持大规模分布式计算。

### 用途

了解专为推理与大模型服务设计的AI加速器的关键规格，包括芯片规模、内存与互联带宽和能效数据，可用于对比AI基础设施方案。

### 证据与限制

性能与能效数字来自谷歌官方报告，部分指标（如相对El Capitan的对比）为厂商口径；文中标注v4/v5p的FP8峰值系模拟推算，芯片发布时称“年内晚些时候可用”。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/ironwood-tpu-age-of-inference)
