---
article_id: 9e421d1c60ebfad29694
source_content_hash: 0b47898207df7eab91deb3ec859b358750ec0890c3f80faae434add9751913ae
generated_at: '2026-11-16T11:47:20+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0b47898207df7eab91de
source_anchor: For select Google Workspace editions admins can establish data loss
  prevention DLP rules for Google Chat
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:20+00:00'
  source_content_hash: 0b47898207df7eab91deb3ec859b358750ec0890c3f80faae434add9751913ae
  reading_scope: full_text
---

# Google Chat 开放数据丢失防护测试

Google Chat 为部分 Google Workspace 版本开放数据丢失防护（DLP）规则，无需加入特定测试计划即可使用。管理员可按群组、空间或私聊，内部或外部参与者，以及消息文本或附件配置规则；系统会扫描敏感信息，并可阻止发送、发送前警告或记录审计事件。

**阅读价值：**可用于保护聊天中的个人或专有信息，按组织、部门或群组建立敏感数据发送控制，并在 Security Investigation Tool 中调查已记录事件。

**证据与限制：**该功能当时为 open beta，默认关闭，仅向指定 Enterprise、Education 和 Teaching & Learning 版本开放；规则效果取决于管理员配置，博客未提供检测准确率或误报数据。

[原文](https://workspaceupdates.googleblog.com/2022/07/add-data-loss-prevention-to-google-chat.html)
