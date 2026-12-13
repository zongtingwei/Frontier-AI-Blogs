---
article_id: f01dd809dd4b1b5f3e70
source_content_hash: 1614d143419c81aba74a07be3a28590ec2153639a5cd5f6ce1cd567935448e57
generated_at: '2026-12-13T12:35:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1614d143419c81aba74a
source_anchor: A prompt can be a question, an instruction, or a goal
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:38+00:00'
  source_content_hash: 1614d143419c81aba74a07be3a28590ec2153639a5cd5f6ce1cd567935448e57
  reading_scope: full_text
---

# Prompting：ChatGPT 与 Codex 提示词编写指南

博客介绍 ChatGPT 的提示词编写方法：提示可以是问题、指令或目标，无需固定格式，并建议按目标、上下文、输出和边界四部分补充信息。内容还涵盖用后续消息迭代改进结果、Codex 的 steer 与 queue 消息机制、语音听写，以及针对聊天、ChatGPT Work 和 Codex（IDE、CLI、云、GitHub PR 审查等）的具体示例工作流。

**阅读价值：**可作为编写有效提示词的操作手册：学习如何描述期望结果、附加文档/图片/联网搜索等上下文、设置关键边界、要求最终自检，以及在 Codex 中利用 /plan、/review、截图原型和云端重构等具体工作流。

**证据与限制：**内容为官方使用指南，示例效果未给出量化评测；插件、连接源、Goal mode 等功能 availability 依计划与工作区设置而定；Codex 运行在沙箱中且云任务默认关闭联网。

[原文](https://learn.chatgpt.com/docs/prompting)
