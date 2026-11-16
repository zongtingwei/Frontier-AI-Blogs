---
article_id: 99044e98a30238e350e0
source_content_hash: 8404ab58a2a4cd54299295cf377c88196eb45acba1b38298b158f73f4635955a
generated_at: '2026-11-16T11:33:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8404ab58a2a4cd542992
source_anchor: We are introducing updates to the logic and parameter support for a
  targeted set
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:26+00:00'
  source_content_hash: 8404ab58a2a4cd54299295cf377c88196eb45acba1b38298b158f73f4635955a
  reading_scope: full_text
---

# Google Sheets 更新部分函数的错误提示、参数支持和计算逻辑

博客介绍 Google Sheets 对部分函数进行更新：HYPERLINK、VALUE、T.TEST 等更准确暴露失效网址、零方差分母等底层错误，避免掩盖数据问题。HYPGEOM.DIST、NORM.S.DIST、LOGNORM.DIST 等增加参数支持，改善外部表格导入兼容性；CUMIPMT、FREQUENCY 等调整计算逻辑，旨在让结果更精确且可预测。

**阅读价值：**帮助维护者确定复杂表格排错、外部文件导入和公式结果复核时应重点检查的函数类别。

**证据与限制：**更新仅涉及选定函数，正文未逐项列出新参数或计算规则，也未给出量化验证；当时面向 Workspace 客户和个人账号提供，管理员与用户均无设置开关。

[原文](https://workspaceupdates.googleblog.com/2026/03/greater-control-and-error-visibility-for-Google-Sheets-formulas.html)
