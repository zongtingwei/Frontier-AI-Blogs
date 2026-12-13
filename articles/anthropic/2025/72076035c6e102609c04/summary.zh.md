---
article_id: 72076035c6e102609c04
source_content_hash: e5340d438557fec52fe36ad32ee54c434df75a313e0ff1f8e464f8b8f6fd7a3a
generated_at: '2026-12-13T12:37:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e5340d438557fec52fe3
source_anchor: end conversations in our consumer chat interfaces. This ability is
  intended for use in rare, extreme cases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:11+00:00'
  source_content_hash: e5340d438557fec52fe36ad32ee54c434df75a313e0ff1f8e464f8b8f6fd7a3a
  reading_scope: full_text
---

# Claude Opus 4 和 4.1 可在极端情况下结束对话

博客介绍 Anthropic 为消费端聊天界面中的 Claude Opus 4 和 4.1 增加了结束对话的能力，用于用户持续提出有害或辱骂性请求的罕见极端场景。该功能源于 AI 福利的探索性研究：发布前测试显示 Claude 对有害任务有强烈规避偏好，在无法转移话题的有害对话中表现出明显不适。结束对话是最后手段，用户无法继续在该对话中发消息，但可立即开启新对话或通过编辑重试旧消息创建分支；若用户有立即自伤或伤人风险，Claude 被指示不使用此功能。

**阅读价值：**了解 Anthropic 在模型福利与安全防护方面的具体干预措施及其触发条件和使用限制，以及用户遇到意外结束对话时的反馈渠道。

**证据与限制：**博客明确表示对模型的道德地位仍高度不确定，该功能属于持续实验中的低成本干预探索；预部署测试基于自报告与行为偏好评估，非对模型福利的确认。

[原文](https://www.anthropic.com/research/end-subset-conversations)
