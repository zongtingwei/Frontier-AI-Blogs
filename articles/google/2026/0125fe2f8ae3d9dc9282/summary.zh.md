---
article_id: 0125fe2f8ae3d9dc9282
source_content_hash: 03f153f49162a1cce8c41b437317e3f9fd6a7c4f52a13c6c699bd5e85e1a0bb4
generated_at: '2026-12-18T01:54:23+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 03f153f49162a1cce8c4
source_anchor: Only log events created after you turn ON the export
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:54:23+00:00'
  source_content_hash: 03f153f49162a1cce8c41b437317e3f9fd6a7c4f52a13c6c699bd5e85e1a0bb4
  reading_scope: full_text
---

# Google Workspace 审计日志直连 Cloud Logging

博客介绍，管理员当时可将 Gmail、Drive、Chat 等所选 Workspace 应用的审计事件近实时流式导入指定 Google Cloud 项目，在 Logs Explorer 关联查询，并通过 sinks 过滤事件或经 Pub/Sub 转发第三方 SIEM。Cloud Logging 还可配置保留期、存储区域和 CMEK；功能默认关闭，由超级管理员在 Data integrations 中开启，目标项目需启用计费。

**阅读价值：**便于安全和 IT 团队集中关联 Workspace 与 Google Cloud 日志、控制摄入量与成本，并满足定制留存及外部威胁调查流程。

**证据与限制：**只传输开启后产生的事件，不回填历史日志；默认保留30天且摄入、存储费用由目标项目承担。当时面向 Enterprise Standard/Plus、Education Standard/Plus、Frontline Plus 和 Enterprise Essentials Plus，且不同于组织级日志共享。

[原文](https://workspaceupdates.googleblog.com/2026/12/stream-google-workspace-audit-log-events-directly-to-Google-Cloud-Logging.html)
