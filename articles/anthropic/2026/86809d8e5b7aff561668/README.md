# Claude Desktop 通过第三方提供商测试 Design 与 Slides

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-19

博客介绍，当 Claude Desktop 通过用户配置的提供商运行时，例如 Amazon Bedrock、Google Cloud、Microsoft Foundry 或自建的兼容网关，用户可请求线框图等设计或幻灯片，并直接在 artifact 中编辑。可从 Artifacts 页面或输入 /design、/slides 启动，Claude 也可自行选择类型；5.11492.0 或更高版本还能遵循本机添加或管理员以插件发布的设计系统。

### 用途

适用于在自有或指定模型提供渠道下生成并编辑设计稿、演示文稿，以及按既有设计系统统一输出和选择导出格式。

### 证据与限制

功能默认关闭，管理员须先启用 Artifacts，再启用 Design、Slides 或两者。设计和幻灯片不能在 Claude 内与其他用户共享；设计可导出 HTML、PDF、PNG，幻灯片可导出 PowerPoint、PDF、HTML。

[原文](https://claude.com/changelog/design-and-slides-in-claude-desktop-beta)
