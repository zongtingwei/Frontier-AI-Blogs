---
article_id: 817c471ccd2000378f7d
source_content_hash: 78482641c9944b82bebd7bc3e2145d2f843aee97d8d6ebe8c7fc09a72af797dd
generated_at: '2026-11-16T12:41:52+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 78482641c9944b82bebd
source_anchor: estimate the size of the export, and then choose to proceed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:51+00:00'
  source_content_hash: 78482641c9944b82bebd7bc3e2145d2f843aee97d8d6ebe8c7fc09a72af797dd
  reading_scope: full_text
---

# Vault 新增 Count API 用于预估导出大小

博客宣布 Vault API 新增 Count API，可显示与搜索查询匹配的消息、文件或其他数据项数量。管理员可据此预估导出大小，选择继续导出或调整查询以减少数据项，从而降低因数据量过大导致导出错误的概率。该功能面向管理员，对最终用户无影响。

**阅读价值：**管理员可在执行 Vault 导出前先用 Count API 评估查询规模，避免导出失败；官方文档提供了 API 说明和示例。

**证据与限制：**为当时发布说明，2020 年 10 月 15 日起逐步推出；仅适用于持有 Vault 附加许可的版本，不适用于 Essentials、Business Starter、Business Standard 及 G Suite Education 等客户。

[原文](https://workspaceupdates.googleblog.com/2020/10/vault-count-api-estimate-size.html)
