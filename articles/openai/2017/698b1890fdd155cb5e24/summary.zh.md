---
article_id: 698b1890fdd155cb5e24
source_content_hash: d8f5d83fecf1be352c0328e291aae96c5532aaa56f01fb1a293c6e41752917ca
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: The underlying technique was developed as a step towards safe AI systems
validation: schema, Chinese text, exact source anchor, source version
---

# 收集人类反馈

文章介绍当时开源的 RL-Teacher，通过偶尔收集人类反馈训练智能体，面向奖励难以手工定义的强化学习问题。系统包括学习人类偏好的奖励预测器、依据预测奖励学习的示例智能体，以及收集反馈的网页应用，并预集成包括 PPO 在内的三种算法。正文称除智能体外，系统代码不足一千行 Python，并提供项目文档入口。

**阅读价值：**可用于理解人类反馈如何连接奖励建模与策略训练，也为搭建小型反馈采集实验提供模块划分参考。

**证据与限制：**这是工具发布介绍，未提供反馈样本需求、性能对照或安全性验证；以安全 AI 为动机不等于已经证明系统安全。

[原文](https://openai.com/index/gathering-human-feedback)
