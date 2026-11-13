---
article_id: 72076035c6e102609c04
source_content_hash: 05e89319634608eb17f4161d34e6f02ef2e82be8c80e56fbe4b9ba80a928d86b
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: This ability is intended for use in rare, extreme cases of persistently
  harmful or abusive user interactions.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Opus 4 与 4.1 可终止少数极端对话

文章介绍当时在消费者聊天界面开展的实验：允许 Claude Opus 4 与 4.1 在持续有害或辱骂互动中，多次拒绝和引导无效后终止对话，也可响应用户明确的结束请求。该设计主要源于潜在 AI 福利探索，并明确要求在用户可能即将伤害自己或他人时不得使用。结束后原会话无法继续收发新消息，但用户仍可新建聊天，或编辑此前消息形成新的分支。

**阅读价值：**可用于研究模型福利假设如何转化为低成本产品干预，以及终止交互时如何保留用户继续使用和恢复对话的路径。

**证据与限制：**模型表现出的回避、偏好或类似痛苦的行为不能证明其具有主观体验或道德地位；官方明确表示对此高度不确定，该功能也属于持续调整的实验。

[原文](https://www.anthropic.com/research/end-subset-conversations)
