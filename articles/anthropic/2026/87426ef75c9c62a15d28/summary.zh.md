---
article_id: 87426ef75c9c62a15d28
source_content_hash: 4fb5bc9562c34e70061957d7b90bd37525b6ba59990ef52508f5f576351d5073
generated_at: '2026-12-11T03:01:26+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4fb5bc9562c34e700619
source_anchor: so small tweaks no longer mean switching back to the chat
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:25+00:00'
  source_content_hash: 4fb5bc9562c34e70061957d7b90bd37525b6ba59990ef52508f5f576351d5073
  reading_scope: full_text
---

# Artifact 内直接向 Claude 请求修改的测试功能

博客介绍，用户当时可在可编辑且符合条件的 artifact 内点击角落的 Claude 图标并输入修改要求，不必为小幅调整切回聊天。每次编辑会保存为可通过 Undo 撤销的新版本。

**阅读价值：**适合在查看 artifact 时直接完成局部修改，并保留版本回退路径。

**证据与限制：**该功能当时处于 beta，仅向部分 Pro、Max 和 Ultra 账户推出，覆盖 Claude 网页版、桌面版和移动浏览器；从开始输入起，请求就计入套餐用量限制。

[原文](https://claude.com/changelog/ask-claude-inside-artifacts-beta)
