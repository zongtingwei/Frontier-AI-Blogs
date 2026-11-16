---
article_id: c052b055cead25e0b16b
source_content_hash: d777d4d7366393e7efea1ae6b94879ff1e09db9a3de8d2e0b07184dac0b950b9
generated_at: '2026-11-16T12:44:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d777d4d7366393e7efea
source_anchor: we're adding a Search button below the filtering fields, which you'll
  need to explicitly click
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:08+00:00'
  source_content_hash: d777d4d7366393e7efea1ae6b94879ff1e09db9a3de8d2e0b07184dac0b950b9
  reading_scope: full_text
---

# 管理控制台审核报告改进搜索与筛选体验

博客介绍管理控制台审核报告（Audit Reports）部分的搜索与筛选改进：此前在任一“Filters”字段输入查询后，光标离开该字段即自动开始搜索，体验易混淆；现改为在筛选字段下方新增 Search 按钮，需显式点击才触发搜索。

**阅读价值：**管理员可据此更直观地拉取关键报告，了解当时 Google Apps 管理控制台审核日志功能的交互变更。

**证据与限制：**为 2016 年界面变更公告，仅涉及管理控制台审核报告的搜索触发方式，不涉及报告内容或权限变化。

[原文](https://workspaceupdates.googleblog.com/2016/05/improved-search-and-filter-experience.html)
