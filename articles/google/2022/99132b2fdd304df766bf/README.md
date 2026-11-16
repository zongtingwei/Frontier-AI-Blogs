# Standardised Test Suite：多模态交互智能体的标准化评估方法

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-05-27

博客介绍 DeepMind 提出的 Standardised Test Suite (STS)，用于在时间跨度的多模态交互中评估智能体。方法从真实人类交互数据中挖掘行为场景，智能体观看场景回放、接收指令后离线完成交互，其续接行为由人类评分者标注成功或失败，按成功率排名。作者指出传统代理指标（损失、脚本探测任务）与真实交互评估相关性不佳，而 STS 在保持与交互评估高度相关的同时提供了可控性和速度。

### 用途

可用于了解如何以标准化方式评测面向人类交互的智能体，替代昂贵且缓慢的实时交互评估；早期实验提示标注自动化可能可行，研究者可复用其方法与系统设计。

### 证据与限制

文中自动化标注仅为早期实验结果，尚未成熟；评测仍需人类标注，结论基于博客当时的实验，未给出具体数值结果。

[原文](https://deepmind.google/blog/evaluating-multimodal-interactive-agents)
