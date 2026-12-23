# OpenAI发布IH-Challenge：用强化学习改进前沿模型指令层级

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-10

OpenAI介绍IH-Challenge强化学习训练数据集，用于训练模型按System > developer > user > tool的信任层级解决指令冲突。任务设计遵循指令简单、可用Python脚本客观评分、无跨任务捷径三原则。基于该数据集训练的内部模型GPT-5 Mini-R在多项指令层级基准上提升，如TensorTrust（dev-user）从0.76升至0.91，同时在GPQA Diamond等能力评测上无回归，并对system prompt安全规范更响应、对工具输出中的提示注入攻击更鲁棒。

### 用途

了解如何通过客观可评分的强化学习任务设计规避LLM裁判误判和过度拒绝等训练陷阱；研究者可直接获取公开的IH-Challenge数据集复现指令层级训练实验。

### 证据与限制

结果来自OpenAI自报的内部模型GPT-5 Mini-R实验，基准分数为该博客报告值；Chat WinRate与Preference Score有轻微下降（-0.05与-0.06）；提示注入鲁棒性提升基于静态评测，博客未声称完全防御真实攻击。

[原文](https://openai.com/index/instruction-hierarchy-challenge)
