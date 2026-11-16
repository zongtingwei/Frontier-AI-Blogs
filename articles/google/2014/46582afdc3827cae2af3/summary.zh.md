---
article_id: 46582afdc3827cae2af3
source_content_hash: 698bdc8e5d5f070a1ca881f88eb70ed3c16caf550f3e454d2071dd42941b8d0c
generated_at: '2026-11-16T12:45:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 698bdc8e5d5f070a1ca8
source_anchor: Searching within an OU reduces the number of irrelevant search results
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:07+00:00'
  source_content_hash: 698bdc8e5d5f070a1ca881f88eb70ed3c16caf550f3e454d2071dd42941b8d0c
  reading_scope: full_text
---

# Google Vault 新增按组织单位搜索功能

博客介绍 Vault 用户除按整个域名或按用户账号搜索外，现在可在特定组织单位（OU）内搜索数据。OU 内搜索可减少全域名搜索产生的无关结果，也无需逐一指定账号。在 matter 中搜索时选择 Organization 再选择目标 OU；OU 搜索不能包含具体账号，但仍可指定日期范围和搜索词。适用 Rapid 和 Scheduled 渠道的 Business、Education、Government 版本。

**阅读价值：**管理员可按部门或组织层级缩小 eDiscovery 搜索范围，提高检索效率；官方支持页面说明了具体操作。

**证据与限制：**OU 搜索不支持同时指定账号；功能描述基于当时版本，不代表当前 Vault 状态。

[原文](https://workspaceupdates.googleblog.com/2014/05/organizational-unit-based-search-in.html)
