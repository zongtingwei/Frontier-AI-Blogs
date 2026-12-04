# Claude Code 在无 CLAUDE.md 时读取 AGENTS.md

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-18

博客介绍，项目没有 `CLAUDE.md` 时，Claude Code 当时会改为读取 `AGENTS.md`。团队若用同一份说明文件支持多个编码工具，就无需再保留第二份副本，成员首次打开项目也无需额外设置。

### 用途

便于复用跨编码工具的项目说明，可在 `/config` 的 Project instructions 中更改此行为。

### 证据与限制

需要 Claude Code 2.1.277 或更高版本；在 Amazon Bedrock 或关闭遥测等部分环境中，需要 2.1.281 或更高版本。

[原文](https://claude.com/changelog/claude-code-reads-agents-md)
