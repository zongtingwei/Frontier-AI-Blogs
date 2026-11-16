---
article_id: db0753ae6e65ed2c64ef
source_content_hash: c64b0a6455f245ec5b85df2ca5bfe51bd57cbb3d3f51d498799b97db553e19dc
generated_at: '2026-11-16T07:17:27+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: c64b0a6455f245ec5b85
source_anchor: Gemini automatically detects the intent to schedule a meeting, and
  underlines the relevant text.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:17:27+00:00'
  source_content_hash: c64b0a6455f245ec5b85df2ca5bfe51bd57cbb3d3f51d498799b97db553e19dc
  reading_scope: full_text
---

# Google Chat 借助 Gemini 从聊天对话中直接安排会议

博客介绍，Gemini 可识别 Google Chat 中不超过五人的对话里明确的新会议安排请求，并为相关文字加下划线；悬停后，卡片会依据 Google Calendar 空闲情况提供最多三个候选时间、标出冲突，并从对话填入参会者及生成可编辑的会议标题。用户选定时间并点击 Schedule 后即可创建会议，对话中会显示确认；更多细节可转到 Calendar 配置。

**阅读价值：**可用于了解如何把聊天中的约会讨论转为日历事件，减少手动查找空闲时间、填写参会者及切换应用的步骤。

**证据与限制：**当时首发仅支持网页版英文界面中的私信及最多五人的群聊，需启用智能功能与个性化，并限指定 Workspace 版本或 AI Ultra Access 附加服务。博客未提供意图识别准确率或节省时间的实测数据；分批推出始于2026年11月9日，功能可见可能超过15天。

[原文](https://workspaceupdates.googleblog.com/2026/11/schedule-meetings-in-single-click-from-conversations-in-Google-Chat.html)
