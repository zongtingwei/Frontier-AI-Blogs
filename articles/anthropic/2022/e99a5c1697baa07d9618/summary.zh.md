---
article_id: e99a5c1697baa07d9618
source_content_hash: 5fa88753f3dd5c1b0985264f71ea35a55bcedd3903f74b39a816033110d24e30
generated_at: '2026-11-13T07:45:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: faec2119e898da
source_anchor: The process involves both a supervised learning and a reinforcement
  learning phase.
validation: schema, Chinese text, exact source anchor, source version
---

# Constitutional AI：通过 AI 反馈学习无害性

研究摘要介绍以人类提供的原则清单指导模型自我改进的 Constitutional AI，无须人工逐条标注哪些输出有害。监督学习阶段让模型生成自我批评和修订回答，再以修订内容微调；强化学习阶段由模型比较回答、训练偏好模型，并以其奖励信号进行 RLAIF。作者报告，所得助手能够解释对有害请求的异议而非单纯回避，相关推理方法也改善了人工评价表现与透明度。

**阅读价值：**为减少无害性训练中的人工标注需求提供两阶段流程参考，并展示如何把显式原则转化为修订数据与偏好反馈。

**证据与限制：**输入仅有摘要，没有定量结果或完整失败案例；不使用人工有害性标签不等于完全无人类监督，所报告结果也不保证普遍无害。

[原文](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)
