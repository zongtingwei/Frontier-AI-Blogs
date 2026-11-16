---
article_id: 037799326f5351009dc5
source_content_hash: 3284741440dc2e458c18fb3b38054023299d5fc2b955834d6b078bc1bb5958c7
generated_at: '2026-11-16T11:35:08+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3284741440dc2e458c18
source_anchor: Specifically, we are enhancing Chat event logs to add Chat app related
  events.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:07+00:00'
  source_content_hash: 3284741440dc2e458c18fb3b38054023299d5fc2b955834d6b078bc1bb5958c7
  reading_scope: full_text
---

# Google Chat 新增应用事件日志与使用情况分析

博客介绍 Chat 事件日志新增应用相关事件，帮助管理员查看哪些应用加入了哪些空间、某空间添加过哪些应用，以及移除记录和执行者，并了解组织内热门应用。日志默认收集，当时可通过 Reports API 或 BigQuery 导出后查询和可视化，文中展示了基于导出数据制作的 Looker 图表；Security Investigation Tool 的访问支持仍预告即将推出，终端用户无需操作。

**阅读价值：**可用于梳理空间与应用的对应关系、追踪应用移除操作，并建立组织内应用采用情况报表。

**证据与限制：**Reports API 面向所有 Workspace 客户；BigQuery 限 Frontline Standard/Plus、Enterprise Standard/Plus、Education Standard/Plus 和 Enterprise Essentials Plus。预告中的 SIT 适用范围另含 Cloud Identity Premium；原文未给出热门程度的具体统计口径。

[原文](https://workspaceupdates.googleblog.com/2025/10/more-insight-chat-app-usage-logs.html)
