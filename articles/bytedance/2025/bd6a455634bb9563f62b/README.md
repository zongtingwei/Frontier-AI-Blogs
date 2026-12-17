# POLARIS：面向小模型的模型自适应强化学习方案

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-15

POLARIS由字节跳动Seed与港大、复旦提出，按目标模型动态筛难题、调节采样温度，并用YaRN长度外推和多阶段长上下文RL训练。Qwen3-4B经700步RL后，AIME25/24准确率达79.4%/81.2%，官方称接近Qwen3-235B；超过32K token的回答经YaRN后准确率由26%升至50%以上，方法、数据、代码和模型已开源。

### 用途

提供可复现的数据难度更新、温度分区与动态调整、RoPE外推及训练长度选择方法，适合小模型数学推理RL实验。

### 证据与限制

结论主要基于三个模型、五项推理基准及特定长文本样本，AIME接近大模型不代表通用能力相当。最佳温度、首阶段长度和数据分布依模型而异，官方明确不存在通用超参数。

[原文](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)
