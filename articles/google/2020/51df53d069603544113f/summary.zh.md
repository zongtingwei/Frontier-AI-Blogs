---
article_id: 51df53d069603544113f
source_content_hash: 45af0246ebc7593b9372d39b4345359a6fa9022572a316e55d5d9bb24bcdf13e
generated_at: '2026-11-16T12:41:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 45af0246ebc7593b9372
source_anchor: restrict the ability to download, print, and copy sensitive documents
  through data loss prevention (DLP) rules
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:20+00:00'
  source_content_hash: 45af0246ebc7593b9372d39b4345359a6fa9022572a316e55d5d9bb24bcdf13e
  reading_scope: full_text
---

# DLP 规则新增 IRM 控制测试版：限制敏感文档的下载、打印和复制

博客宣布推出测试版的 DLP 驱动信息权限管理（IRM）控制，管理员在创建或编辑 DLP 规则时可选择禁止评论者和查看者下载、打印和复制文档，减少用户通过打印、复制或下载副本绕过共享限制导致敏感内容外泄的风险。受影响文件的查看者和评论者界面中相关选项将被置灰。

**阅读价值：**帮助管理员在组织层面自动执行敏感文档的单版本控制，降低敏感内容意外或故意泄露的可能，减少依赖终端用户手动设置 IRM 的工作量。

**证据与限制：**该功能为测试版、默认关闭，仅适用于新的 Drive DLP 系统；仅限制 Drive 中查看者和评论者角色，拥有编辑者或所有者权限的用户不受影响；仅面向 G Suite Enterprise、G Suite Enterprise for Education、G Suite for Education 和 G Suite Enterprise Essentials 客户。

[原文](https://workspaceupdates.googleblog.com/2020/07/irm-dlp-google-information-rights-management.html)
