---
article_id: c98d8b161490da4c324a
source_content_hash: 1ac25f16aaa43c97ea00bc81492487ee7132c528fa45ec0a17dc292aa26a0ecd
generated_at: '2026-11-21T03:16:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1ac25f16aaa43c97ea00
source_anchor: core Workspace Studio execution and storage backends, including integrations
  with Gmail, Google Drive, Google Docs, Google Sheets, Google Calendar, Google Meet,
  and Google Chat
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:16:31+00:00'
  source_content_hash: 1ac25f16aaa43c97ea00bc81492487ee7132c528fa45ec0a17dc292aa26a0ecd
  reading_scope: full_text
---

# Google Workspace Studio 支持 Data Regions 数据区域管控

博客介绍 Google Workspace Studio 正式支持 Data Regions，其核心执行与存储后端（含 Gmail、Drive、Docs、Sheets、Calendar、Meet、Chat 集成）遵循美国或欧盟数据区域策略。管理员可在 Admin 控制台的 Data Regions 高级设置中控制用户能否访问非区域化步骤和生成式 AI 功能。若关闭非区域化功能，依赖多区域处理的集成（如 Google Tasks、Webhooks）和 AI 步骤将被停用。

**阅读价值：**管理员可按域、OU 或群组配置数据区域策略，满足金融、医疗、公共部门等受监管行业的数据驻留合规要求，并通过 Security Investigation Tool 审计区域合规状态。文中列出了各版本（Business、Enterprise、Education、Frontline）及附加项的功能覆盖差异。

**证据与限制：**仅覆盖 US 或 EU 两个区域；关闭非区域化功能会同时禁用生成式 AI 功能，且 Workspace Studio 与 Gemini in Workspace 两个控制项均需开启才能使用 AI 功能。版本可用性与默认开关状态以官方帮助文档为准。

[原文](https://workspaceupdates.googleblog.com/2026/11/google-workspace-studio-support-for-Data-Regions-is-now-generally-available.html)
