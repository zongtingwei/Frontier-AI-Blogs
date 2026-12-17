# GPT-5 的 safe-completions 安全训练方法介绍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-07

OpenAI 在 GPT-5 中引入 safe-completion 训练方法，把安全训练的重心从根据用户输入决定拒绝边界，转向关注模型输出的安全性。该方法通过两个训练参数实现：安全约束在后期训练中对违反安全政策的回复施加惩罚，违规越严重惩罚越强；有帮助性最大化则对安全回复按用户目标给予奖励，或提供含安全替代建议的信息性拒绝。官方报告显示，与基于拒绝的训练相比，该方法在双用途问题（如烟花燃放、生物与网络安全领域）上同时提升了安全性和有帮助性，且出错时严重程度更低。

### 用途

帮助读者理解双用途提示处理思路的转变：从输入层面的二元拒绝转向输出层面的安全控制，可用于对比研究不同安全训练方式（refusal vs safe-completion）在提示处理上的行为差异。

### 证据与限制

数据来自 OpenAI 官方对比报告（GPT-5 Thinking 与 OpenAI o3），包括生产模型对比和受控实验，均为官方自报结果；博客未给出具体评分数字，也未覆盖所有风险领域。

[原文](https://openai.com/index/gpt-5-safe-completions)
