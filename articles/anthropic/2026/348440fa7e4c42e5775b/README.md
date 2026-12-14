# VS Code 扩展新增终端命令与打开标签查询

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-13

博客介绍 VS Code 扩展中 Claude 现在可读取集成终端最近的命令及输出，以及当前在标签页中打开的文件，用户可直接在聊天面板询问如“为什么构建失败”而无需复制错误信息。Auto（默认）、Plan 或 Bypass 权限模式下 Claude 可能不经询问即查询；Manual 或 Accept edits 模式下会先询问。可通过权限规则要求每次查询都需批准，或关闭对终端命令、打开标签或两者的访问。

### 用途

帮助使用 VS Code 扩展的开发者快速了解该读取功能的作用范围、各权限模式下的行为差异，以及如何通过权限规则控制或禁用终端命令与打开标签的访问。

### 证据与限制

某些环境不可用，包括使用第三方提供商或关闭遥测的情况。功能行为以博客当时的变更说明为准。

[原文](https://claude.com/changelog/vs-code-reads-terminal-and-tabs)
