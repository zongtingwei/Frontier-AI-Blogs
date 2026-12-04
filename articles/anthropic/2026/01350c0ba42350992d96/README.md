# Claude Code 原生安装包缩小并降低内存占用

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-25

博客介绍，当时 Claude Code 在 Linux x64 上的原生安装和自动更新下载量因采用 zstd 压缩二进制，从约 340 MB 降至约 75 MB。代码改为按需加载，不再让整个包常驻内存，官方称每次会话可节省约 40 至 70 MB；沙箱和 MCP 初始化也不再阻塞首帧，因此启动更快。

### 用途

可用于评估 Linux x64 部署的下载、更新和会话内存成本，并定位启动流程的优化点。

### 证据与限制

下载体积数据仅针对 Linux x64，内存节省为官方概数；文章未提供其他平台结果、测试环境或启动提速幅度。

[原文](https://claude.com/changelog/claude-code-smaller-install)
