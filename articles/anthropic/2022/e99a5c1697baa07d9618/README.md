# Constitutional AI：通过 AI 反馈学习无害性

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-12-15

研究摘要介绍以人类提供的原则清单指导模型自我改进的 Constitutional AI，无须人工逐条标注哪些输出有害。监督学习阶段让模型生成自我批评和修订回答，再以修订内容微调；强化学习阶段由模型比较回答、训练偏好模型，并以其奖励信号进行 RLAIF。作者报告，所得助手能够解释对有害请求的异议而非单纯回避，相关推理方法也改善了人工评价表现与透明度。

### 用途

为减少无害性训练中的人工标注需求提供两阶段流程参考，并展示如何把显式原则转化为修订数据与偏好反馈。

### 证据与限制

输入仅有摘要，没有定量结果或完整失败案例；不使用人工有害性标签不等于完全无人类监督，所报告结果也不保证普遍无害。

[原文](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)
