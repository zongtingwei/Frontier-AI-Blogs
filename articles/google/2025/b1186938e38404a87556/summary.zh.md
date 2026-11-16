---
article_id: b1186938e38404a87556
source_content_hash: 48830597596bb3bbc3f113effe7df1876f37f62a9d6f09a8f1200046b7539c5e
generated_at: '2026-11-16T11:35:07+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 48830597596bb3bbc3f1
source_anchor: By default, Sheets will now only show rows with cells that had changes
  in the selected version.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:06+00:00'
  source_content_hash: 48830597596bb3bbc3f113effe7df1876f37f62a9d6f09a8f1200046b7539c5e
  reading_scope: full_text
---

# Google Sheets 精简版本历史默认仅显示有修改的行

博客介绍，Sheets 版本历史新增默认开启的精简视图，仅显示所选版本中含修改单元格的行，帮助定位编辑记录；若该工作表在所选版本没有变化，则全部行会隐藏。勾选“Show unmodified rows”可恢复显示整张表并突出修改的旧视图；当时公告覆盖所有 Workspace 客户、Workspace Individual 订阅者及个人 Google 账号，无管理员控制。

**阅读价值：**适合审查大型表格的局部修改、追踪编辑者和恢复信息；需要查看上下文时可切回完整行视图。

**证据与限制：**精简视图可能不显示图片等嵌入对象。原文将快速发布起始日期写为2005年9月9日，计划发布日期写为2025年9月23日，年份不一致，不能据此确认前者的正确年份；未提供效率实测。

[原文](https://workspaceupdates.googleblog.com/2025/09/condensed-version-history-google-sheets.html)
