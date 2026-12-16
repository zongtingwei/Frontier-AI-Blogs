# Google Workspace 管理控制台扩展日志事件嵌套筛选

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-15

博客介绍，安全调查工具及审计和调查工具在线性筛选和条件构建器中，为适用日志数据源扩展嵌套筛选。管理员可按网络信息、资源、执行者应用信息和用户设备信息四组属性筛选，其中新增的网络信息支持 IP ASN、地区代码和细分地区代码，以定位与特定网络区域、OAuth 应用、资源及受管或非受管设备相关的可疑活动。该功能自 2026 年 12 月 15 日起向快速发布和计划发布网域全面推出，功能可见需 1 至 3 天。

### 用途

管理员可在安全排查中组合网络、应用、资源和设备条件，缩小跨 Workspace 服务的事件范围。该功能没有单独的管理员控制项，发布后自动出现在适用数据源的筛选菜单和条件构建器中，对最终用户无设置或影响。

### 证据与限制

仅适用于符合 Audit Log 条件的 Google Workspace 版本；安全调查工具和分类标签仅限部分版本。分类标签筛选仍仅支持 Drive 和 Gmail，Resource relation 仍为只读；各属性组只覆盖原文列出的适用数据源。

[原文](https://workspaceupdates.googleblog.com/2026/12/expanded-nested-filtering-across-google-Workspace-log-events-in-the-Admin-console.html)
