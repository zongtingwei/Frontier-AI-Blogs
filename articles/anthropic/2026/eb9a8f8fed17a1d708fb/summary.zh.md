---
article_id: eb9a8f8fed17a1d708fb
source_content_hash: d43cef2316b042ef681b47f4b57af8f4380339912d9d76f02c01f1ccc0379ba9
generated_at: '2026-12-04T12:17:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d43cef2316b042ef681b
source_anchor: Each row shows the session, its last response, and when
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:38+00:00'
  source_content_hash: d43cef2316b042ef681b47f4b57af8f4380339912d9d76f02c01f1ccc0379ba9
  reading_scope: full_text
---

# Claude Code 命令行新增 Agent view

博客介绍，Claude Code CLI 当时的 Agent view 将运行中、等待用户和已完成的会话集中在一个列表中，每行显示会话、最后回复及最近操作时间。用户可查看最后一轮并内联回答、按 Enter 接入会话，也可通过左方向键或 claude agents 打开视图，并用 /bg 或 claude --bg 在后台运行会话。该功能为研究预览，面向 Pro、Max、Team、Enterprise 和 Claude API 套餐。

**阅读价值：**适合并行管理多个 Claude Code 会话，快速识别待处理事项、回复最近一轮或重新接入指定会话。

**证据与限制：**当时仅为指定套餐上的研究预览；博客未说明会话数量上限、性能或可靠性表现。

[原文](https://claude.com/changelog/claude-code-agent-view)
