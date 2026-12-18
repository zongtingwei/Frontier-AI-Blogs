---
article_id: bb4559fb85eefb33bf8c
source_content_hash: 2180008f3b31af5373b034d35bcd94590f9f0de4f8e1f663851284f1e6ce177d
generated_at: '2026-12-18T01:57:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2180008f3b31af5373b0
source_anchor: agents build a series of six distinct strategies and counterstrategies
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:11+00:00'
  source_content_hash: 2180008f3b31af5373b034d35bcd94590f9f0de4f8e1f663851284f1e6ce177d
  reading_scope: full_text
---

# OpenAI 捉迷藏多智能体环境中的工具使用涌现

OpenAI 在模拟捉迷藏环境中训练两组智能体对抗：蓝队躲避红队视线，红队追捕。仅靠团队输赢奖励（藏方全员隐藏得 +1，否则 -1），没有直接的工具使用激励，训练中出现六种递进的策略与反策略，如搭建掩体。训练采用 self-play 加 Proximal Policy Optimization、实体中心的注意力表示，并沿用 OpenAI Five 与 Dactyl 的训练设施。

**阅读价值：**可用于理解多智能体竞争如何自发产生课程式复杂行为，以及与基于计数的内在动机探索方法的定性对比；博客还开源了一套领域特定的迁移评测任务，可作为衡量多智能体学习进展的参考。

**证据与限制：**结果来自特定模拟环境与大规模训练，博客提到大批量训练是进入后期策略阶段的关键；迁移测试表现提升有限，技能表示纠缠、难在小样本下微调，作者认为该评测方法的信号尚待更复杂环境验证。

[原文](https://openai.com/index/emergent-tool-use)
