# OpenAI o1-mini：面向 STEM 推理的低成本模型介绍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-12

博客介绍 o1-mini，一个在预训练阶段针对 STEM 推理优化、并使用与 o1 相同高强度强化学习流程训练的小型模型。当时在 AIME 数学竞赛上得分 70.0%（o1 为 74.4%，o1-preview 为 44.6%），在 Codeforces 达到 1650 Elo，并在 GPQA、MATH-500 等部分基准上超过 GPT-4o，但 MMLU 等非 STEM 事实性知识任务表现较弱。发布时面向 tier 5 API 用户，价格比 o1-preview 低 80%，ChatGPT Plus、Team、Enterprise 和 Edu 用户可用作 o1-preview 的替代，速率上限更高、延迟更低，在示例中比 o1-preview 快约 3-5 倍。

### 用途

可用于了解 o1-mini 当时的定位与性能数据：适合需要推理而无需广泛世界知识的应用；其安全评估表（如 StrongREJECT jailbreak 评测 0.83 对 GPT-4o 的 0.22）可作为对比模型安全性的参考。

### 证据与限制

数据反映 2024 年 9 月发布时情况，o1-mini 现已从 API 退役。评测结果为官方自报基准与人类偏好评估，非第三方复核；非 STEM 事实知识（日期、传记、常识问答）仅相当于 GPT-4o mini 等小型模型。

[原文](https://openai.com/index/openai-o1-mini-advancing-cost-efficient-reasoning)
