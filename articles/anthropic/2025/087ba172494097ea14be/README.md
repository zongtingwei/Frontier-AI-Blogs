# 桌面扩展：为 Claude Desktop 简化 MCP 服务器安装

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-26

文章介绍把本地 MCP 服务器、依赖和清单封装为桌面扩展，通过图形界面安装与配置，减少手动编辑配置文件和处理环境依赖的负担。文中说明内置 Node.js、系统钥匙串存储敏感配置、自动更新及企业管理能力，并开放规范与工具链；页面更新注明扩展名由 .dxt 改为 .mcpb，旧格式仍兼容。

### 用途

适合 MCP 开发者参考分发打包、配置声明和跨平台适配，也可帮助企业评估扩展目录、预装和禁用策略。

### 证据与限制

文章描述的是预览阶段、版本号为 0.1 的规范，且所给文本缺少多处命令与配置示例。打包和钥匙串保护不能单独证明扩展代码安全，或保证业务数据不会被发送到外部。

[原文](https://www.anthropic.com/research/desktop-extensions)
