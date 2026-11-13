---
article_id: 087ba172494097ea14be
source_content_hash: 8cbd77aacf726661fffc77a13a8d7ffbfb436eefec30e88e9c0a880ee7a5e769
generated_at: '2026-11-13T07:27:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 389a5e8d7a6a2c
source_anchor: The only required file in a Desktop Extension is a manifest.json.
validation: schema, Chinese text, exact source anchor, source version
---

# 桌面扩展：为 Claude Desktop 简化 MCP 服务器安装

文章介绍把本地 MCP 服务器、依赖和清单封装为桌面扩展，通过图形界面安装与配置，减少手动编辑配置文件和处理环境依赖的负担。文中说明内置 Node.js、系统钥匙串存储敏感配置、自动更新及企业管理能力，并开放规范与工具链；页面更新注明扩展名由 .dxt 改为 .mcpb，旧格式仍兼容。

**阅读价值：**适合 MCP 开发者参考分发打包、配置声明和跨平台适配，也可帮助企业评估扩展目录、预装和禁用策略。

**证据与限制：**文章描述的是预览阶段、版本号为 0.1 的规范，且所给文本缺少多处命令与配置示例。打包和钥匙串保护不能单独证明扩展代码安全，或保证业务数据不会被发送到外部。

[原文](https://www.anthropic.com/research/desktop-extensions)
