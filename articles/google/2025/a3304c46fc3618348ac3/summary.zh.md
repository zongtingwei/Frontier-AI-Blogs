---
article_id: a3304c46fc3618348ac3
source_content_hash: 831b3500f2e19783d3ddfaf510459035c8bb38d693d6cde4392d6082afdbd8b9
generated_at: '2026-11-16T11:35:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 831b3500f2e19783d3dd
source_anchor: To ensure more domains and email addresses are properly recognized
  by these functions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:38+00:00'
  source_content_hash: 831b3500f2e19783d3ddfaf510459035c8bb38d693d6cde4392d6082afdbd8b9
  reading_scope: full_text
---

# Google Sheets 改进 ISEMAIL 和 ISURL 格式识别

博客介绍，Google Sheets 调整 ISEMAIL 和 ISURL 的判定方式，以更准确识别格式正确的电子邮件地址和网址，使更多符合格式的输入返回 TRUE。更新完全推出后，将同时影响新建公式和已有公式。官方计划从2025年8月25日起向快速发布域和计划发布域延长分批推出，功能可见性可能需要超过15天，且没有管理员或用户设置开关。

**阅读价值：**可用于改进表格中电子邮件地址和网址的格式检查；维护既有数据校验流程时，可关注旧公式判定结果是否发生变化。

**证据与限制：**原文未列出新增识别的域名、详细判定规则或准确率数据，也未声称能够验证邮箱或网站实际可访问。公布的适用范围包括所有 Workspace 客户、Individual 订阅用户和个人 Google 账户用户。

[原文](https://workspaceupdates.googleblog.com/2025/08/improving-isemail-isurl-google-sheets.html)
