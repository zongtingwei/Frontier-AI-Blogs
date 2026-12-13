# Claude Opus 4 和 4.1 可在极端情况下结束对话

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-15

博客介绍 Anthropic 为消费端聊天界面中的 Claude Opus 4 和 4.1 增加了结束对话的能力，用于用户持续提出有害或辱骂性请求的罕见极端场景。该功能源于 AI 福利的探索性研究：发布前测试显示 Claude 对有害任务有强烈规避偏好，在无法转移话题的有害对话中表现出明显不适。结束对话是最后手段，用户无法继续在该对话中发消息，但可立即开启新对话或通过编辑重试旧消息创建分支；若用户有立即自伤或伤人风险，Claude 被指示不使用此功能。

### 用途

了解 Anthropic 在模型福利与安全防护方面的具体干预措施及其触发条件和使用限制，以及用户遇到意外结束对话时的反馈渠道。

### 证据与限制

博客明确表示对模型的道德地位仍高度不确定，该功能属于持续实验中的低成本干预探索；预部署测试基于自报告与行为偏好评估，非对模型福利的确认。

[原文](https://www.anthropic.com/research/end-subset-conversations)
