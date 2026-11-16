# Google Sheets 更新部分函数的错误提示、参数支持和计算逻辑

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-07

博客介绍 Google Sheets 对部分函数进行更新：HYPERLINK、VALUE、T.TEST 等更准确暴露失效网址、零方差分母等底层错误，避免掩盖数据问题。HYPGEOM.DIST、NORM.S.DIST、LOGNORM.DIST 等增加参数支持，改善外部表格导入兼容性；CUMIPMT、FREQUENCY 等调整计算逻辑，旨在让结果更精确且可预测。

### 用途

帮助维护者确定复杂表格排错、外部文件导入和公式结果复核时应重点检查的函数类别。

### 证据与限制

更新仅涉及选定函数，正文未逐项列出新参数或计算规则，也未给出量化验证；当时面向 Workspace 客户和个人账号提供，管理员与用户均无设置开关。

[原文](https://workspaceupdates.googleblog.com/2026/03/greater-control-and-error-visibility-for-Google-Sheets-formulas.html)
