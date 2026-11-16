---
article_id: c7c78c0813f7fa04283c
source_content_hash: ff0d94a418d30aa5353b32074f3fed9deef400160b8dcc4fdedb62faa031a406
generated_at: '2026-11-16T11:27:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ff0d94a418d30aa5353b
source_anchor: the number of apps with access to this sensitive information has decreased
  by more than 98 percent.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:03+00:00'
  source_content_hash: ff0d94a418d30aa5353b32074f3fed9deef400160b8dcc4fdedb62faa031a406
  reading_scope: full_text
---

# Project Strobe 收紧 Chrome 扩展与 Drive API 数据访问规则

博客介绍 Project Strobe 的新政策：Chrome 扩展必须选择实现功能所需且访问数据最少的权限，处理用户内容或个人通信的更多扩展须发布隐私政策，计划当年夏季实施。Drive API 政策拟于次年初生效，将第三方访问限制到特定文件，并核验备份服务等需要更广访问的公开应用；官方还报告，此前 Android 短信和通话记录权限调整后，拥有这些权限的应用数量减少超过98%。

**阅读价值：**可作为扩展权限审查、隐私披露和文件级授权设计的历史案例，帮助区分最小权限要求与更广访问所需的核验。

**证据与限制：**98%指拥有敏感信息访问权限的应用数量降幅，不是泄露或攻击减少比例；新政策当时尚待实施，本文不代表现行规则或独立效果评估。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/update-project-strobe-new-policies-chrome-and-drive)
