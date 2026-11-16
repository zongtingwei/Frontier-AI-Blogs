# Qwen-Scope：面向 Qwen3 与 Qwen3.5 系列的稀疏自编码器可解释性工具包

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-30

博客介绍 Qwen-Scope，官方在 Qwen3 与 Qwen3.5 系列共 7 个大模型（含 dense 与 MoE）的隐藏层中插入并训练稀疏自编码器（SAE），共发布 14 组 SAE 权重，每个模型用 0.5B 预训练 token 训练，SAE 宽度从 32K 到 128K 不等。博客展示了四类应用：推理时通过特征激活控制输出（语言、实体、风格）；用少量种子数据做文本分类（如有毒文本）并基于未激活特征定向合成数据，报告训练数据效率比提升约 15 倍；在 SFT 中针对语码混杂、在 RL 中放大重复生成等异常特征设计损失或采样策略；通过特征覆盖分析评测集冗余。

### 用途

可用于理解 Qwen 系列模型内部特征表示，以及参考其特征引导的数据合成、针对性微调和基准数据集选择方法；开源 SAE 权重可在 Hugging Face 与 ModelScope 获取。

### 证据与限制

效率提升（约 15 倍）与分类效果为官方自报结果，具体实验设置和细节需查阅其技术报告；SAE 仅基于每模型 0.5B token 训练，特征覆盖范围有限；应用描述以 Qwen3 与 Qwen3.5 系列为对象，效果未必适用于其他模型。

[原文](https://qwen.ai/blog?id=qwen-scope)
