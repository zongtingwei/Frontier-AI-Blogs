---
article_id: 229fd28deb2bbf459916
source_content_hash: 38c83f094e4d4defd94c11021ec8d89550d87acab5be851f1e0fdfa75d8e3f8e
generated_at: '2026-12-19T06:29:45+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 38c83f094e4d4defd94c
source_anchor: Web search lets Claude search the web and read linked pages
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:45+00:00'
  source_content_hash: 38c83f094e4d4defd94c11021ec8d89550d87acab5be851f1e0fdfa75d8e3f8e
  reading_scope: full_text
---

# Claude Enterprise 默认启用网页搜索

博客介绍，网页搜索当时已对新 Enterprise 组织默认开启；2027 年 1 月 15 日也会对未保存相关设置的现有 Enterprise 组织开启，并加入可使用聊天的自定义角色。该功能让 Claude 搜索网页及读取链接页面，搜索结果计入用量；组织可在 Organization settings > Capabilities 中选择 Keep disabled 保持关闭。

**阅读价值：**Enterprise 管理员可据此提前决定默认策略，避免在不需要网页访问或希望控制用量时被自动启用。

**证据与限制：**HIPAA、CMEK 组织及 K-12 项目不受此次变更影响；现有组织若要保持关闭，须在 1 月 15 日前操作。

[原文](https://claude.com/changelog/web-search-on-by-default)
