---
article_id: 0e35385a3669055eb197
source_content_hash: a7ef440edf23202a310c929a944049442d6f2c11797e691d8c5a88cdef54393c
generated_at: '2026-12-13T12:33:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a7ef440edf23202a310c
source_anchor: Each submission is checked and safety-scanned as soon as you submit,
  so you catch issues early.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:59+00:00'
  source_content_hash: a7ef440edf23202a310c929a944049442d6f2c11797e691d8c5a88cdef54393c
  reading_scope: full_text
---

# 为 Claude 构建插件：目录提交流程与使用分析官方介绍

博客介绍 Claude 插件（plugin）作为第三方扩展的主要形式，可打包 MCP 连接器、Agent Skills 或两者。开发者可通过新的目录提交入口提交单个 MCP 连接器或插件包（插件包托管在 GitHub，Claude Code 中还可含 LSP、命令、hooks 和 agents），提交时自动校验和安全扫描，并可跟踪审核状态、查看建议修改。上线后提供按产品界面和版本统计的安装数据及列表浏览、搜索来源分析；同时支持 MCP 2.0 无状态核心及 MCP Apps、Enterprise Managed Auth 两项扩展。

**阅读价值：**帮助开发者了解插件提交的两种方式、审核与发布流程，以及上线后可用的使用与发现分析功能，便于按数据优化修复和新功能优先级；同时说明 MCP 2.0 及扩展可用于改进聊天内交互 UI 和企业 OAuth 体验。

**证据与限制：**提交入口面向付费 Claude 计划开发者；博客属产品公告，未给出具体审核时限或通过率；部分功能（如统一发现体验、更多 MCP 特性支持）为官方宣布的后续计划，实际可用性以官方文档为准。

[原文](https://claude.com/resources/articles/build-plugins-for-claude)
