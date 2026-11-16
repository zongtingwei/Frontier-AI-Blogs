---
article_id: 0ec29d47cfdd4b53053c
source_content_hash: 035ea9c46da785b33a7ca2505e0bb49f6c19d137aed834b5171d061bf63abdac
generated_at: '2026-11-16T12:53:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 035ea9c46da785b33a7c
source_anchor: First, we are shifting the definition of the metrics shown to reflect
  the change in file activity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:27+00:00'
  source_content_hash: 035ea9c46da785b33a7ca2505e0bb49f6c19d137aed834b5171d061bf63abdac
  reading_scope: full_text
---

# Google Drive 管理后台改用活动指标并显示共享范围

博客介绍 G Suite Admin console 对 Google Drive 报告的调整：指标改为反映文件活动，例如“新增 Google 文档”，而不是域内拥有文件的绝对数量；这一变化影响所有报告 Drive 文件的后台仪表板和指标。报告还新增共享可见性，可区分文件是共享到域外还是仅在域内，并把此前只能通过 Admin SDK Reports API 获取的指标直接放入管理后台。

**阅读价值：**管理员可用较新的文件活动和共享范围数据检查域内 Drive 使用情况、识别外部共享，并在管理后台集中查看报告。

**证据与限制：**这是当时面向所有 G Suite 版本、仅管理员可见的产品更新；博客未提供具体指标数值，也未说明报告数据之外的审计能力。

[原文](https://workspaceupdates.googleblog.com/2017/10/google-drive-reporting-will-show.html)
