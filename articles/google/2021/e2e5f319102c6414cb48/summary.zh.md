---
article_id: e2e5f319102c6414cb48
source_content_hash: f8781294ec8cd913af7d647f550b1434192802b9af65ede8ca81daf37aeada80
generated_at: '2026-11-16T12:45:33+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f8781294ec8cd913af7d
source_anchor: Configure a “Fixed order” pattern where incoming ring group calls will
  ring members
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:33+00:00'
  source_content_hash: f8781294ec8cd913af7d647f550b1434192802b9af65ede8ca81daf37aeada80
  reading_scope: full_text
---

# Google Voice ring groups新增呼叫顺序和时长控制

博客介绍管理员可为 Google Voice ring groups 设置“Fixed order”固定顺序，让来电按预定成员顺序呼叫，并调整呼叫转入“unanswered call”行为前的最长响铃时间，原先固定为 30 秒。固定顺序会跳过正在通话或启用“请勿打扰”的成员，响铃时长也可用于 fixed 和 round robin 模式。

**阅读价值：**适合大型或分工明确的呼叫组，按优先级分配来电并限制无人接听前的等待时间。

**证据与限制：**功能仅适用于拥有 Google Voice standard 或 premier license 的 Workspace 和 G Suite 客户，不适用于 starter license；博客未说明实际接通率变化。

[原文](https://workspaceupdates.googleblog.com/2021/05/additional-admin-controls-for-google.html)
