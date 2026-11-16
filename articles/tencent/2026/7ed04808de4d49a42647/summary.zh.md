---
article_id: 7ed04808de4d49a42647
source_content_hash: 85d15dbe479ff402c8b74fc48bdeac09749b4afb7df31fc300fa3d8e96e902da
generated_at: '2026-11-16T12:54:05+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 85d15dbe479ff402c8b7
source_anchor: 实现了 1.25-bit 极致量化。该版本仅需约 440MB 存储空间即可部署
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:05+00:00'
  source_content_hash: 85d15dbe479ff402c8b74fc48bdeac09749b4afb7df31fc300fa3d8e96e902da
  reading_scope: full_text
---

# Hy-MT2 多语言翻译模型系列：架构、训练方法与评测

博客介绍腾讯混元 Hy-MT2 翻译模型系列（Hy-MT2-1.8B、7B 和 30B-A3B，MoE 与稠密架构并存），支持 33 种语言互译。训练采用约 1T token 的 MT-oriented Mid-training 与 Family-Centric Post-training（RG-OPD、语系 RL、Cross-family OPD），并基于 AngelSlim 提供 FP16 至 1.25-bit（Sherry 稀疏三值量化）多种精度。官方评测称 Hy-MT2-30B-A3B 在 WMT25 GEMBA 上超越 Gemini 3.1 Pro^T，1.25-bit 版本约 440MB、A15 推理速度较 4-bit 提升 1.5 倍。

**阅读价值：**可用于了解其以语系为核心的蒸馏与 RL 训练流水线、MQM 五维 LLM 裁判奖励设计，以及自建基准 WildMTBench（2,000 样本）、DomainMTBench（24,000 样本）和 IFMTBench（7,344 样本）的构成；为翻译模型选型与端侧量化部署提供参考。

**证据与限制：**所有性能对比均为厂商自报评测结果，未经独立复现；基准由官方构建；多轮通用指令遵循（Multi-IF）表现弱于部分基线；量化收益数据基于特定硬件（苹果 A15）。

[原文](https://hunyuan.tencent.com/blog/100041)
