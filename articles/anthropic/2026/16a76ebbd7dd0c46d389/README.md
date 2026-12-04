# claude.ai 技能和插件同步到 Claude Code

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-17

claude.ai 账户已启用的技能和插件可同步到使用同一账户登录的终端 Claude Code 会话，无需重复安装或维护两份配置。若 Claude 在终端编辑已同步技能，Claude Code 会提示更改未保存到账户并说明保存方法；将 syncClaudeAiSkills 或 syncClaudeAiPlugins 设为 false 可分别退出同步。

### 用途

减少网页账户与终端开发环境之间的重复配置，并明确终端修改的保存状态及关闭同步的方法。

### 证据与限制

同步仅针对同一账户登录的终端会话；终端中的技能编辑默认不会自动保存回账户。

[原文](https://claude.com/changelog/claude-code-syncs-skills-and-plugins)
