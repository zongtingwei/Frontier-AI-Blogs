---
article_id: 6c6cfaa6e99f58c533dc
source_content_hash: d6d63e01a0dd5d3bf5eb3b2290841d2fbe1a14349e3a1d2b208e64c14ad015d3
generated_at: '2026-11-16T11:31:32+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d6d63e01a0dd5d3bf5eb
source_anchor: This unified rule flow helps organizations elevate their security posture
  to proactively mitigate insider risks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:31+00:00'
  source_content_hash: d6d63e01a0dd5d3bf5eb3b2290841d2fbe1a14349e3a1d2b208e64c14ad015d3
  reading_scope: full_text
---

# Google Drive 将数据敏感度与共享对象纳入统一保护规则

博客介绍 Google Drive 统一数据保护规则，将此前分开管理的信任规则与 DLP 条件结合，在同一规则中评估文件敏感度及共享对象。管理员可用分类标签或 DLP 条件识别内容，并按组织单位、群组或域限制共享，支持禁止所有外部共享、仅允许指定对象共享，以及禁止向指定对象共享三种模式。

**阅读价值：**可用于设计按内容敏感度区分的共享边界，例如限制敏感文件外发或仅允许指定部门与外部域访问。

**证据与限制：**原文说明配置能力，未提供降低内部风险或数据外泄的实测结果。管理员需在数据保护规则中选择 Google Drive 和“block sharing”，用户无设置项；当时适用于 Enterprise Standard/Plus、Education Standard/Plus、Enterprise Essentials 和 Frontline Standard/Plus，自2026年9月14日起逐步推出，最长15天可见。

[原文](https://workspaceupdates.googleblog.com/2026/09/set-up-sharing-boundaries-for-google-Drive-with-unified-data-protection-rules.html)
