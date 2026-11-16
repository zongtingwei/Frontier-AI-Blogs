---
article_id: ec51140f9d2f3a0728cc
source_content_hash: 30812a55bbfdbed2efe0a98cd2b12289f23eab4357f93e3ac05eaef699cda890
generated_at: '2026-11-16T11:09:26+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 30812a55bbfdbed2efe0
source_anchor: these fields are now retained directly in the pivot table editor sidebar
  as reusable source fields
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:26+00:00'
  source_content_hash: 30812a55bbfdbed2efe0a98cd2b12289f23eab4357f93e3ac05eaef699cda890
  reading_scope: full_text
---

# Google Sheets 数据透视表保留并复用分组字段

博客介绍 Google Sheets 数据透视表新增分组字段持久化：自定义分组及日期、时间、数字分组字段会保留在透视表编辑器侧栏作为可复用源字段，可从活动布局中取消使用而不丢失配置，随时重新添加或修改。同时改进与 Microsoft Excel (.xlsx) 的互通，导入含分组字段的透视表时不再丢失自定义分组，导入导出均保留分组配置。

**阅读价值：**用户可复用已有分组字段并安全地与 Excel 文件往返交换透视表，无需手动重建分组。

**证据与限制：**无管理员控制；Rapid Release 自2026年8月25日起、Scheduled Release 自9月14日起逐步推出。

[原文](https://workspaceupdates.googleblog.com/2026/08/preserve-and-reuse-grouped-pivot-table-fields-in-Google-Sheets.html)
