# Claude Code 沙箱化：超越权限弹窗的安全与自主运行

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-08

博客介绍 Claude Code 从逐条权限批准模式转向基于操作系统级特性的沙箱方案，包含两项新功能：一是沙箱化 bash 工具（研究预览、部分开源），通过文件系统隔离限制可访问目录、通过网络隔离仅允许经代理连接已批准域名，基于 Linux bubblewrap 和 MacOS seatbelt 实现；二是 Claude Code on the web，在云端隔离沙箱中运行会话，git 凭证经自定义代理以作用域凭证验证，敏感凭证不进入沙箱。博客说明有效的沙箱需要文件系统与网络隔离并用，否则被注入的代理可能窃取文件或外传数据。

### 用途

可用于了解如何在 Claude Code 中通过 `claude --sandbox` 配置沙箱以减少权限弹窗、防范提示注入导致的文件修改与数据外泄，以及自建 agent 时参考其开源沙箱运行时限制进程可访问的目录和网络域名。

### 证据与限制

沙箱化 bash 工具当时为研究预览阶段，部分开源链接在文中尚为占位符；安全效果依赖于文件系统与网络隔离同时启用及用户正确配置允许的路径与域名，博客未提供量化安全评测数据。

[原文](https://claude.com/resources/articles/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous)
