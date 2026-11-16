---
article_id: 678db5a134222170f5cf
source_content_hash: 53f9c68183b70a462558289bc17ce26d47a3ba2e6791b9f448127d0404ff6af8
generated_at: '2026-11-16T11:34:06+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 53f9c68183b70a462558
source_anchor: developers can connect dropdowns to external data sources that query
  and filter results in real-time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:03+00:00'
  source_content_hash: 53f9c68183b70a462558289bc17ce26d47a3ba2e6791b9f448127d0404ff6af8
  reading_scope: full_text
---

# Google Chat 应用下拉菜单支持动态外部数据源

博客介绍 Google Chat 应用下拉菜单连接动态外部数据源的能力，可随用户输入实时查询和筛选，适用于工单分配、大型数据库文件选择等包含数千选项的流程。更新支持模糊搜索，并让静态和远程数据源在网页、Android 与 iOS 上提供边输入边搜索；开发者还能设置触发查询的最少字符数，官方称动态加载可避免大型静态列表带来的延迟。

**阅读价值：**为开发者设计大量候选项的选择控件提供依据，可用输入阈值控制查询触发，减少用户翻找长列表的操作。

**证据与限制：**当时公告称已向所有 Workspace 客户和 Workspace Individual 订阅者开放，需由开发者实现，管理员和终端用户无设置项。性能改善属于官方描述，未提供延迟测量或负载测试结果。

[原文](https://workspaceupdates.googleblog.com/2026/03/new-dynamic-data-source-support-for-dropdowns-in-Google-Chat-apps.html)
