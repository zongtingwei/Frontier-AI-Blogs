---
article_id: 802bbbd6ea60b20cf301
source_content_hash: a8c7b6c431ac1fc1951d1f507bef9ab5a43c6fb19e3c38d79d68cc456f30fc0c
generated_at: '2026-11-16T11:51:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a8c7b6c431ac1fc1951d
source_anchor: documents that have been clicked on by a large number of users will
  be prioritized
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:38+00:00'
  source_content_hash: a8c7b6c431ac1fc1951d1f507bef9ab5a43c6fb19e3c38d79d68cc456f30fc0c
  reading_scope: full_text
---

# 在 Cloud Search 排名中使用文档热度

Cloud Search 排名开始考虑文档热度：被大量用户点击的文档会在整体搜索结果中获得更高优先级。博客称，这有助于优先展示与查询匹配且更常用的文档，从而减少寻找相关资料所需的时间和操作。

**阅读价值：**适合管理员和搜索集成开发者利用用户点击行为改善结果排序，帮助用户更快发现常用文档。

**证据与限制：**功能默认启用；通过 Cloud Search Query API 使用时必须采用默认搜索结果重定向 URL。可用范围取决于 Cloud Search 和 Google Workspace 版本，多个版本及 G Suite Basic、Business 不支持。

[原文](https://workspaceupdates.googleblog.com/2022/04/document-popularity-cloud-search-rankings.html)
