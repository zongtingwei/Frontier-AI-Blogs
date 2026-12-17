# Seed-Thinking-v1.5 推理模型的数据、强化学习与训练系统

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-14

Seed-Thinking-v1.5 是总参数200B、激活20B的 MoE 推理模型，采用可验证与非可验证数据、双轨奖励模型，以及 SFT 和 RL 两阶段训练。团队还介绍 HybridFlow、流式推理系统和三层并行架构，并构建 BeyondAIME 以区分高难度数学能力。官方列出 AIME 2024 得分86.7、Codeforces pass@8 为55.0%、GPQA 为77.3%，称人工评价较 DeepSeek R1 高8%、单位推理成本低50%。

### 用途

可用于参考可验证数据清洗、非可验证任务偏好训练、长思维链 SFT、强化学习稳定性及 MoE 分布式训练系统的设计。

### 证据与限制

指标、成本、训练提速3倍和验证器训练／测试准确率超过99%均来自团队报告，缺少统一第三方复现；当时 API 计划4月17日起测试、BeyondAIME 将公开，不应写成长期可用。

[原文](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed)
