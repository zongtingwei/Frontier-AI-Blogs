# Claude Code 云端会话支持调用本地工具

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-30

博客介绍，当 Claude 桌面应用在本机打开并保持连接时，Claude Code 云端会话当时可处理本机文件并运行命令。用户需在桌面应用中开启并确认“Let cloud sessions run commands here in auto mode”，且先启用“Let your phone and claude.ai start sessions here”。自动模式不会每次询问，但减少权限提示并不等于保证安全。

### 用途

便于从云端会话继续操作本机开发环境，同时明确自动执行所需的设置与权限风险。

### 证据与限制

当时仅在 Pro、Max 和 Ultra 套餐的 macOS、Linux 上以研究预览提供；自动模式可在本机直接运行命令，且官方明确不保证安全。

[原文](https://claude.com/changelog/local-folders-in-cloud-sessions)
