---
article_id: f9e766483000142db268
source_content_hash: 0da09fc7b54452657636fc2aca2a5383f5f47b46139ad88e3434db297dedd2de
generated_at: '2026-11-16T12:42:53+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0da09fc7b54452657636
source_anchor: dynamic groups can now be defined by querying custom user attributes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:42:52+00:00'
  source_content_hash: 0da09fc7b54452657636fc2aca2a5383f5f47b46139ad88e3434db297dedd2de
  reading_scope: full_text
---

# 用自定义用户属性和组织单位查询增强动态群组

博客介绍动态群组新增两类查询：可按自定义用户属性定义群组，此功能为无需报名的开放测试；也可按用户所属组织单位定义群组，该功能已正式开放。管理员可用这些条件自动维护邮件列表、访问控制和群组策略，例如按子公司所在地或 job_skill 属性筛选成员。

**阅读价值：**适合已维护自定义用户字段或组织单位的企业，用查询自动同步成员，减少手工维护和成员遗漏。

**证据与限制：**功能仅适用于 Enterprise Standard、Enterprise Plus 和 Education Plus；自定义属性查询仍是开放测试。管理员必须先定义相应字段或组织单位，博客未说明查询更新延迟或大规模性能。

[原文](https://workspaceupdates.googleblog.com/2021/12/dynamic-groups-custom-user-attributes-orgunit-.html)
