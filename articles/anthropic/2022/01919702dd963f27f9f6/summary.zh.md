---
article_id: 01919702dd963f27f9f6
source_content_hash: 3075ad6a5efec54063e2d2ad42b5fcae2f7ba8086185544a63cbc6bdc0fed17f
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: We apply preference modeling and reinforcement learning from human
  feedback
validation: schema, Chinese text, exact source anchor, source version
---

# 通过人类反馈强化学习训练有帮助且无害的助手

研究使用偏好建模与人类反馈强化学习（RLHF）微调语言模型，使其成为有帮助且无害的助手，并报告这种对齐训练改善了几乎所有所测 NLP 评测表现，且能兼容 Python 编程和摘要等专项训练。研究还探索每周利用新的人类反馈更新偏好模型与策略的在线训练，并发现强化学习奖励与策略相对初始状态的 KL 散度平方根近似线性相关。

**阅读价值：**为比较对齐训练与专项能力训练的兼容性、设计持续收集人类反馈的迭代流程提供研究参考。

**证据与限制：**输入仅为摘要，未提供具体评测、模型规模及效果数值；所述改善和近似关系不能直接外推到所有任务或训练设置。

[原文](https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback)
