# Claude Code mods 入门教程

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-01

博客介绍 Claude Code mods：运行在会话内的 JavaScript/TypeScript 插件模块，通过 register(on) 注册钩子，可观察、改写或拦截事件并绘制自定义 UI。教程从空文件夹构建约 80 行的 Token Weather（在提示符上方显示上下文窗口用量预报），并演示 Blast Radius（高危 Bash 命令确认面板）和 Replay Theater（逐 diff 回放本轮文件编辑）两个示例，覆盖验证、测试与通过 marketplace 分享。需要 Claude Code 2.1.287 或更高版本，mods 默认开启。

### 用途

可作为编写首个 Claude Code mod 的实操指南：了解 hooks 链式结构（observe/rewrite/answer 三种操作）、$.state 持久化、热重载注意事项，以及 claude plugin validate/test 等工具的用法；示例代码在 anthropics/claude-code-playground 仓库可对照。

### 证据与限制

内容为官方教程，基于特定版本（2.1.287+）的 API，接口细节可能随版本变化。Blast Radius 作者自述只是安全网而非权限系统，读命令文本无法拦截 $() 包装、别名或脚本调用。博客发布时 Anthropic 官方 Claude Code 仓库 mods/ 目录含带测试的官方 mod 源码供参考。

[原文](https://claude.dev/blog/getting-started-with-claude-code-mods)
