---
article_id: d6dec39eb04e2cc1a06e
source_content_hash: f15d0e6be33b94a1dec8f9cceccead244e9269c4177966f12661d290d8b97848
generated_at: '2026-11-25T00:58:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f15d0e6be33b94a1dec8
source_anchor: Workspace APIs and MCP servers to give large-scale and AI tool developers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:58:00+00:00'
  source_content_hash: f15d0e6be33b94a1dec8f9cceccead244e9269c4177966f12661d290d8b97848
  reading_scope: full_text
---

# Google Workspace 发布 MCP 服务器、CLI、标准化用量层级与管理员策略

博客宣布 Workspace MCP 服务器和官方 Workspace CLI 正式可用，为 AI 代理提供受管连接 Gmail、Drive、Docs、Sheets 等应用的途径，并区别于传统 REST API 以降低 token 成本与延迟。同时推出 Standard（免费限额）和 Scaled（更高配额）两级用量层级，自2027年4月1日起对超出每日免费额度的用量计费；AI 代理自2027年2月1日起须通过 MCP 而非 REST API 访问数据。配套的 Workspace AI Tools Addendum 与管理员控制（OAuth 识别、人工确认、DLP、审计日志）用于组织层面的代理访问治理。

**阅读价值：**开发者可据此规划从 REST API 迁移到 MCP 的改造时间表，管理员可了解如何在 Admin 控制台配置代理访问、HITL 确认规则和审计日志；超过 Standard 限额的项目需在期限前标记为内部项目或切换 Scaled 层级。

**证据与限制：**本摘要仅基于博客介绍内容，具体功能可用性、配额数字和执行日期以官方文档为准；Gmail、Drive、Calendar 先行，其他数据访问机制的层级调整在未来数月推进。

[原文](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)
