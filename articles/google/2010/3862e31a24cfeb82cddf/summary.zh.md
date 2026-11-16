---
article_id: 3862e31a24cfeb82cddf
source_content_hash: 101050d152ee69b02368afb41b6f1579d0183a57e82f0b8c425fdaa34a01e0fd
generated_at: '2026-11-16T12:46:22+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 101050d152ee69b02368
source_anchor: attempts to find the values for straightforward facts about specific
  things
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:21+00:00'
  source_content_hash: 101050d152ee69b02368afb41b6f1579d0183a57e82f0b8c425fdaa34a01e0fd
  reading_scope: full_text
---

# 新版 Google Spreadsheets 编辑器新增格式刷和 GoogleLookup 函数

博客介绍新版 Google Spreadsheets 编辑器当时新增两个功能：格式刷可将对某个单元格/列/行应用的格式复制到其他元素；GoogleLookup 函数尝试查找特定事物的简单事实值，公式格式为 =GoogleLookup("entity"; "attribute")，例如 =GoogleLookup("Ireland"; "internet users")。

**阅读价值：**说明两个功能的具体用法：格式刷通过点击油漆刷图标后选择目标单元格应用相同格式；GoogleLookup 提供查询简单事实数据的公式写法示例。

**证据与限制：**GoogleLookup 函数仅支持英文，且其返回结果为当时自动查找的简单事实，准确性未经验证。2010 年公告，不代表当前功能。

[原文](https://workspaceupdates.googleblog.com/2010/06/format-painter-and-googlelookup.html)
