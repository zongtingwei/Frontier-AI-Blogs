---
article_id: c015e9c10deadd1abfd1
source_content_hash: f92224611599366bf4597902fd126db9763194e9a9d0bb29324cab2accb85e02
generated_at: '2026-12-19T06:29:40+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f92224611599366bf459
source_anchor: We’re expanding the actions third-party AI agents can take on a user's
  behalf via Workspace MCP and CLI
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:39+00:00'
  source_content_hash: f92224611599366bf4597902fd126db9763194e9a9d0bb29324cab2accb85e02
  reading_scope: full_text
---

# Google Workspace 扩展 MCP、CLI 与代理审批控制

Google Tasks 新增创建、重命名任务列表和移动任务 3 个 MCP 工具，既有工具增加星标、创建时排序、附加 Gmail 邮件及只读来源链接；Google Chat 新增表情回应、创建会话及成员管理 5 个工具。相应操作可通过 Workspace CLI 执行，命令列表标明读写属性，CLI 可用 npm 安装并要求 Node.js 22+。Workspace Studio 支持查看第三方 MCP 审批历史、撤销已保存的 Always allow 权限，此类权限仍在 90 天后自动过期。

**阅读价值：**开发者可据此扩展 Tasks、Chat 代理操作并区分读写审查；用户和管理员可检查、收回第三方代理权限，理解 Studio 管理路径。

**证据与限制：**操作仍受既有用户审查和管理员治理约束。组织关闭、限制或不含 Workspace Studio 时，用户不能通过 Studio 设置查看或撤销权限，但 90 天过期仍有效，也可在 Google 账号连接设置中撤销整体应用访问。公告当时称已向所有 Workspace 客户和个人 Google 账号提供。

[原文](https://workspaceupdates.googleblog.com/2026/12/new-workspace-mcp-and-cli-updates-and-workspace-studio-approval-controls.html)
