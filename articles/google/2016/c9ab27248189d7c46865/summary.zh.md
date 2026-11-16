---
article_id: c9ab27248189d7c46865
source_content_hash: ee768b087f5f45eb38f65b88edd568b781bda5ad1e866c33887a5cd735e8517f
generated_at: '2026-11-16T12:44:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ee768b087f5f45eb38f6
source_anchor: set the maximum number of times a calculation with a circular reference
  can take place
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:06+00:00'
  source_content_hash: ee768b087f5f45eb38f65b88edd568b781bda5ad1e866c33887a5cd735e8517f
  reading_scope: full_text
---

# Google Sheets 新增迭代计算设置及菜单搜索等功能

博客介绍网页版 Sheets 新增迭代计算设置（File > Spreadsheet settings > Calculation > Iterative calculation），可设置循环引用计算的最大次数，并可指定“收敛阈值”——当 successive 计算结果差值小于阈值时停止计算。同期还宣布两项改进：Android 版 Sheets 界面针对从右到左语言优化，以及网页版 Sheets 支持从帮助菜单搜索菜单项（类似 Docs 和 Slides）。

**阅读价值：**需要含循环引用的模型（如递推预算）的用户可控制迭代次数与收敛条件以避免错误；使用 RTL 语言的用户和习惯菜单搜索的用户可获得操作效率提升。

**证据与限制：**迭代计算设置先发布至 Rapid release，Scheduled release 于 2017 年 1 月 9 日推出；逐步发布，功能可见可能超过 3 天。

[原文](https://workspaceupdates.googleblog.com/2016/12/new-iterative-calculation-settings-and.html)
