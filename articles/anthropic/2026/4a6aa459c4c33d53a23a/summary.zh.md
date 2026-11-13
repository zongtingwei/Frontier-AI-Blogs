---
article_id: 4a6aa459c4c33d53a23a
source_content_hash: 5a6a7b0ed431630375fdeffa123162d99e75e627c0fc0848cdb37e3a77a02a14
generated_at: '2026-11-13T06:25:32+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c0dd16df9a057a
source_anchor: A mod is a small JavaScript or TypeScript file that runs inside your
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Code mods 入门

文章以显示上下文用量的 Token Weather 为例，讲解当时 Claude Code mods 的插件结构、事件钩子、界面绘制、热重载、状态保存与测试发布流程。Mod 是会话内常驻的 JavaScript 或 TypeScript 模块，可通过钩子链观察、改写或直接响应事件，并用宿主状态在重载后保留数据。教程另以 Blast Radius 展示危险命令复核，以 Replay Theater 展示逐步回看文件修改。

**阅读价值：**提供可复用的插件开发步骤，适合参考构建上下文仪表、团队工作流提示和修改审阅界面，尤其解释了状态持久化与事件链协作。

**证据与限制：**教程针对当时的 Claude Code 2.1.287 及以后版本，API 可能变化，所给文本部分符号乱码；命令复核示例可被别名或脚本绕过，不能替代权限规则，第三方 mod 具有 Claude Code 的访问能力。

[原文](https://claude.dev/blog/getting-started-with-claude-code-mods)
