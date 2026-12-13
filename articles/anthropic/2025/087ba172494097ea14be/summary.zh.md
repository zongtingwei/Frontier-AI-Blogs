---
article_id: 087ba172494097ea14be
source_content_hash: ce600211ef6e385fd71b853371f4b6d50f20af7960bc023b7b6f3811c19c80ff
generated_at: '2026-12-13T12:37:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ce600211ef6e385fd71b
source_anchor: Desktop Extensions (`.mcpb` files) solve these problems by bundling
  an entire MCP server
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:27+00:00'
  source_content_hash: ce600211ef6e385fd71b853371f4b6d50f20af7960bc023b7b6f3811c19c80ff
  reading_scope: full_text
---

# Desktop Extensions：Claude Desktop 的 MCP 服务器一键安装格式

博客介绍 Desktop Extensions（.mcpb 文件），将本地 MCP 服务器及其依赖打包为单个可安装文件，用户下载后双击即可安装，无需开发者工具、手动编辑 JSON 配置或处理依赖冲突。manifest.json 声明功能与用户配置，API 密钥等敏感信息存入操作系统钥匙串，Node.js 运行时随 Claude Desktop 内置，扩展支持自动更新。官方同步开源 MCPB 规范与打包工具，并提供内置扩展目录、企业 Group Policy/MDM 管理、扩展屏蔽与私有目录部署等选项。

**阅读价值：**开发者可按博客的四步流程（创建 manifest、声明用户配置、打包、本地测试）将现有 MCP 服务器封装为 .mcpb 分发；企业管理员可了解预装、屏蔽和禁用扩展目录等管控方式；用户可据此理解安装流程与密钥存储机制。

**证据与限制：**博客发布时规范版本为 0.1，官方明示规格和 macOS/Windows 实现可能随时间演变；功能以当时 Claude Desktop 预览版为准，文中 .dxt 到 .mcpb 的命名变更亦属当时状态，具体支持情况需以当前官方文档为准。

[原文](https://www.anthropic.com/research/desktop-extensions)
