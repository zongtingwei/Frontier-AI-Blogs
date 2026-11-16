---
article_id: e3b34dca226ac3c66f07
source_content_hash: e61b7ae517ee6c4fa6f0463c067af567efcc4c924eda8c036cfb80db7fec3d40
generated_at: '2026-11-16T12:56:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e61b7ae517ee6c4fa6f0
source_anchor: new Apps Script projects will be parented by a new
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:06+00:00'
  source_content_hash: e61b7ae517ee6c4fa6f0463c067af567efcc4c924eda8c036cfb80db7fec3d40
  reading_scope: full_text
---

# Apps Script 项目纳入 GCP 资源层级以增强管理员管控

博客介绍 Apps Script 管理 GCP 项目方式的变更：新建 Apps Script 项目的关联 GCP 项目将置于组织根下新建的 system-gsuite > apps-script 文件夹中，从而受 IT 管理员定义的组织政策约束。开发者无需再进入 Cloud Console 启用 Google API，在 Apps Script 编辑器中即可完成。

**阅读价值：**IT 管理员可借此对 Apps Script 项目实施集中管控，如限制 Cloud 项目 ACL 域名、指定可访问的 API、禁止创建新 GCE 实例；内部创建的项目在 Google Security Checkup 中也不再被标记为“有风险”。

**证据与限制：**变更仅针对新建项目；未定义组织政策的组织不会自动获得管控；该功能发布时已在 Rapid 和 Scheduled Release 域可用。

[原文](https://workspaceupdates.googleblog.com/2019/05/more-control-apps-script-policies-google.html)
