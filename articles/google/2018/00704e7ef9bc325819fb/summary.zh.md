---
article_id: 00704e7ef9bc325819fb
source_content_hash: be162283262b6913c2739439e52664900853a04a0072849d12641a79888ff85e
generated_at: '2026-11-16T12:42:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: be162283262b6913c273
source_anchor: you’ll also see the number of accounts with matches. You can then download
  a list
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:38+00:00'
  source_content_hash: be162283262b6913c2739439e52664900853a04a0072849d12641a79888ff85e
  reading_scope: full_text
---

# Google Vault 搜索新增保管人计数与保存的查询

官方公告两项改进：在 Google Vault 搜索 Gmail 邮件时，除结果总数外还可查看有匹配结果的账户数量，并可下载账户列表及各账户匹配邮件数，帮助确定调查中的关键保管人；管理员还可通过 Vault Matters API 以编程方式读取、创建和删除保存的搜索查询，将搜索参数复制到其他案件。计数功能仅适用于 Gmail 邮件搜索。

**阅读价值：**帮助调查或合规人员评估审查资源、识别关键保管人；API 支持让团队跨案件复用搜索条件，节省配置时间。

**证据与限制：**计数功能仅支持 Gmail 邮件搜索；API 及计数功能仅面向管理员，且需 G Suite Business、Enterprise、Enterprise for Education 或 Vault 附加许可。

[原文](https://workspaceupdates.googleblog.com/2018/11/custodian-counts-saved-search-queries-google-vault.html)
