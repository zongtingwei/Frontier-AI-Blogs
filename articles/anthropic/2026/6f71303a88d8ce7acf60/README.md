# Plugins API 正式发布并支持企业插件管理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-14

博客介绍，Plugins API 当时已正式发布，符合条件的 Claude Enterprise 组织可从自有工具列出插件、发布插件及版本、指定成员使用的版本和访问权限，并下载版本文件审查或在连接前检查 Git marketplace 内容。发布流水线可用它上传新版本，出现故障时切回成员先前使用的版本。

### 用途

便于将插件发布、版本固定、访问控制和回滚纳入组织现有的管理工具及发布流程。

### 证据与限制

仅限符合条件的 Claude Enterprise 组织。主要所有者须在 Organization settings > API 创建 Enterprise Admin API key；查看插件需 read:plugins，发布、设版本或改访问权限需 write:plugins。

[原文](https://claude.com/changelog/plugins-api-is-generally-available)
