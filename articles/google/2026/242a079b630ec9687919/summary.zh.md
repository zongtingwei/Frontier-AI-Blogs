---
article_id: 242a079b630ec9687919
source_content_hash: 2be5aa90a571ea4896190cfea1575aeb4780881e9677315a61848a574a1b550c
generated_at: '2026-12-16T03:43:41+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2be5aa90a571ea489619
source_anchor: These expanded filters help administrators trace suspicious activity
  across Workspace services by isolating events
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:43:41+00:00'
  source_content_hash: 2be5aa90a571ea4896190cfea1575aeb4780881e9677315a61848a574a1b550c
  reading_scope: full_text
---

# Google Workspace 管理控制台扩展日志事件嵌套筛选

博客介绍，安全调查工具及审计和调查工具在线性筛选和条件构建器中，为适用日志数据源扩展嵌套筛选。管理员可按网络信息、资源、执行者应用信息和用户设备信息四组属性筛选，其中新增的网络信息支持 IP ASN、地区代码和细分地区代码，以定位与特定网络区域、OAuth 应用、资源及受管或非受管设备相关的可疑活动。该功能自 2026 年 12 月 15 日起向快速发布和计划发布网域全面推出，功能可见需 1 至 3 天。

**阅读价值：**管理员可在安全排查中组合网络、应用、资源和设备条件，缩小跨 Workspace 服务的事件范围。该功能没有单独的管理员控制项，发布后自动出现在适用数据源的筛选菜单和条件构建器中，对最终用户无设置或影响。

**证据与限制：**仅适用于符合 Audit Log 条件的 Google Workspace 版本；安全调查工具和分类标签仅限部分版本。分类标签筛选仍仅支持 Drive 和 Gmail，Resource relation 仍为只读；各属性组只覆盖原文列出的适用数据源。

[原文](https://workspaceupdates.googleblog.com/2026/12/expanded-nested-filtering-across-google-Workspace-log-events-in-the-Admin-console.html)
