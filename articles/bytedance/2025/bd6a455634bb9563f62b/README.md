# POLARIS：ByteDance Seed 开源 RL 训练方法让 Qwen3-4B 数学推理接近 235B 大模型

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-15

ByteDance Seed 联合香港大学和复旦大学发布 POLARIS 强化学习训练方法，核心思路是针对具体模型定制数据与超参数。方法包括：构建并动态更新偏难题的数据分布（从 DeepScaleR-40K 和 AReaL-boba-106k 筛选出 53K 数据）、从'受控探索区'初始化并分阶段动态调整采样温度（Qwen3-4B 初始温度 1.4）、用 YaRN（factor 1.5）做长度外推、以及直接以最大长度（40K）训练而非先短后长。仅 700 步 RL 训练后，Qwen3-4B 在 AIME25 达 79.4%、AIME24 达 81.2%，超过部分更大的闭源模型；YaRN 使超过 32K token 的长回答准确率从 26% 提升到 50% 以上。

### 用途

可复用其开源的训练数据构建、动态温度调整、YaRN 长度外推和分段训练长度选择等具体配置，用于小模型 RL 数学推理训练；训练脚本、数据和模型已在 GitHub 和 Hugging Face 开源。

### 证据与限制

结果基于官方报告的 AIME24/25 等 5 个推理基准评测，主要针对 Qwen3-4B、Qwen3-1.7B 和 DeepSeek-R1-Distill-Qwen-7B 三个模型；温度分区、训练长度策略等结论来自实验观察，对不同模型可能需要重新标定，不代表通用最优配置。

[原文](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)
