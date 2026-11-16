---
article_id: e9afaea44e3ff87280d1
source_content_hash: 4c13bff657db57a5013ae9bd0017174ea13110323060dfc663e1419f05f96a2a
generated_at: '2026-11-16T12:53:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4c13bff657db57a5013a
source_anchor: add a rectangular block of cells to any spreadsheet on the web
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:19+00:00'
  source_content_hash: 4c13bff657db57a5013ae9bd0017174ea13110323060dfc663e1419f05f96a2a
  reading_scope: full_text
---

# Google Sheets 支持插入和删除成组单元格

博客介绍，Google Sheets 网页版新增在任意位置插入或删除一个矩形单元格块的功能，插入时周围单元格相应下移或右移，适合处理含多个表格、数据区域无法整行整列移动的表格。操作入口为 Insert 菜单（插入）和 Edit 菜单（删除），也可右键单元格使用。

**阅读价值：**帮助需要维护含多个独立数据区域的表格的用户，在不打乱相邻内容的情况下调整布局。

**证据与限制：**该次发布仅限网页版，发布节奏为 Rapid release，Scheduled release 定于 2017 年 3 月 6 日；移动端未提及。

[原文](https://workspaceupdates.googleblog.com/2017/01/insert-and-delete-groups-of-cells-in.html)
