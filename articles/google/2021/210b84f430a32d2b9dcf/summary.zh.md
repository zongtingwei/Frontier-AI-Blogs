---
article_id: 210b84f430a32d2b9dcf
source_content_hash: d493fca14c7839246739696e298d433a7b16f68aa9111742b44f221e888a35b3
generated_at: '2026-11-16T11:52:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d493fca14c7839246739
source_anchor: boost Google Cloud Search results using the Cloud Search Query API
  for third party data sources
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:30+00:00'
  source_content_hash: d493fca14c7839246739696e298d433a7b16f68aa9111742b44f221e888a35b3
  reading_scope: full_text
---

# Google Cloud Search 新增 Contextual Boost 改进搜索结果

博客介绍通过 Cloud Search Query API 为第三方数据源新增结果提升（Contextual Boost）功能，在索引时定义文档上下文、查询时应用相应上下文值，实现搜索个性化。支持的上下文属性包括位置、部门和任职年限等，且可组合多个属性进一步精确结果。

**阅读价值：**管理员可利用文档上下文提高特定用户群（如某地区员工、销售团队、新员工）搜索结果的相关性，减少搜索时间。功能默认开启，可参考文档了解基于项目上下文的排名提升方法。

**证据与限制：**仅适用于 Google Cloud Search 客户，面向第三方数据源的 Query API；功能发布时即已可用，最终用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2021/05/improve-google-cloud-search-results.html)
