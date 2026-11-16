---
article_id: 927254692208ec100ef5
source_content_hash: ae6fceb730f79a9a7d614155772c89f911b95ebf405083a2a8bcbad5605da76a
generated_at: '2026-11-16T11:20:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ae6fceb730f79a9a7d61
source_anchor: You can simply upload a ZIP file of your chat history from other
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:38+00:00'
  source_content_hash: ae6fceb730f79a9a7d614155772c89f911b95ebf405083a2a8bcbad5605da76a
  reading_scope: full_text
---

# 将其他 AI 的记忆与聊天历史迁移到 Gemini

博客介绍当时面向所有消费者账户逐步推出的迁移工具。导入记忆时，用户把建议提示词交给原 AI 应用生成偏好摘要，再贴回 Gemini，由 Gemini 分析并保存兴趣、关系和个人背景；导入完整历史则上传其他服务商的聊天记录 ZIP，之后可搜索旧对话并继续。授权后 Personal Intelligence 还可结合 Gmail、Photos、Search 历史及既往 Gemini 聊天，“past chats”也更名为“memory”。

**阅读价值：**给出从其他 AI 服务迁移偏好与历史的具体操作路径，减少重新说明个人背景和查找旧对话的成本。

**证据与限制：**功能当时处于逐步上线阶段，记忆迁移依赖另一应用生成的摘要，历史迁移依赖可取得的 ZIP 文件；跨 Google 应用个性化还需用户授权，博客未提供迁移完整性或安全性的独立测试。

[原文](https://blog.google/innovation-and-ai/products/gemini-app/switch-to-gemini-app)
