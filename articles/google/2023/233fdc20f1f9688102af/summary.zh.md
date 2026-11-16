---
article_id: 233fdc20f1f9688102af
source_content_hash: 9c2eec1b7d20316b227ef773f13ad80f0db994b4e8f7327fa0a2a86a447a338a
generated_at: '2026-11-16T11:46:00+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9c2eec1b7d20316b227e
source_anchor: documents that have been clicked on by the user in the past
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:00+00:00'
  source_content_hash: 9c2eec1b7d20316b227ef773f13ad80f0db994b4e8f7327fa0a2a86a447a338a
  reading_scope: full_text
---

# Cloud Search 增加个性化与点击加权

Cloud Search API 增加 Personalization Boost 和 Click Boost。用户过去点击过的文档，或其他用户在相似查询中点击过的文档，会在搜索结果中获得更高排序，从而使结果更贴近使用行为。功能默认可用，由管理员或开发者配置排名策略。

**阅读价值：**适合通过用户点击信号改善企业文档检索排序，减少寻找相关文件的时间。

**证据与限制：**这是基于点击行为的排序调整，不等同于内容质量或事实相关性的独立评估；仅面向 Cloud Search 客户，且需要管理员配置。

[原文](https://workspaceupdates.googleblog.com/2023/04/cloud-search-personalization-click-boost.html)
