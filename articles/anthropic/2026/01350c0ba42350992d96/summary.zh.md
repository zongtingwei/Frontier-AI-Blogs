---
article_id: 01350c0ba42350992d96
source_content_hash: 8aefd063e507c05f84a8a8b1d8ffb8a65d4aa991ec02fdc5621aa955af4c41e8
generated_at: '2026-12-04T12:16:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8aefd063e507c05f84a8
source_anchor: Claude Code's native install and auto-update downloads drop from about
  340 MB
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:39+00:00'
  source_content_hash: 8aefd063e507c05f84a8a8b1d8ffb8a65d4aa991ec02fdc5621aa955af4c41e8
  reading_scope: full_text
---

# Claude Code 原生安装包缩小并降低内存占用

博客介绍，当时 Claude Code 在 Linux x64 上的原生安装和自动更新下载量因采用 zstd 压缩二进制，从约 340 MB 降至约 75 MB。代码改为按需加载，不再让整个包常驻内存，官方称每次会话可节省约 40 至 70 MB；沙箱和 MCP 初始化也不再阻塞首帧，因此启动更快。

**阅读价值：**可用于评估 Linux x64 部署的下载、更新和会话内存成本，并定位启动流程的优化点。

**证据与限制：**下载体积数据仅针对 Linux x64，内存节省为官方概数；文章未提供其他平台结果、测试环境或启动提速幅度。

[原文](https://claude.com/changelog/claude-code-smaller-install)
