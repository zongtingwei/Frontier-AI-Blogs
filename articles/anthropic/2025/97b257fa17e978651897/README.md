# Persona vectors：监测与控制语言模型性格特质

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-01

博客介绍 Anthropic 从模型神经网络激活中提取名为 persona vectors 的活动模式，代表“邪恶”、谄媚、幻觉等性格特质。通过对比模型表现出某特质与不表现时的激活来提取向量，并用 steering 注入验证因果关系。在 Qwen 2.5-7B-Instruct 和 Llama-3.1-8B-Instruct 上演示了三种应用：监测部署或训练中的人格漂移、训练期间预防性 steering 防止不良特质形成（MMLU 分数几乎无下降），以及标记会诱发不良特质的训练数据，包括 LMSYS-Chat-1M 中人工和 LLM judge 都难以察觉的样本。

### 用途

可用于理解模型人格变化的内部机制，为模型开发者提供监测对话中或训练中性格漂移、过滤问题训练数据、以及在训练中预防不良特质的参考方法。

### 证据与限制

实验基于两个开源模型与自建数据集及 LMSYS-Chat-1M，属研究性验证；事后反向 steering 会降低模型智能，预防性 steering 的长期与跨模型效果未在博客中展示。

[原文](https://www.anthropic.com/research/persona-vectors)
