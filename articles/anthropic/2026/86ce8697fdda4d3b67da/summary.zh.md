---
article_id: 86ce8697fdda4d3b67da
source_content_hash: e336adee7ee29696eeff807ee961958942d377753ca5260a03571e8fc2c0244f
generated_at: '2026-12-12T02:41:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: e336adee7ee29696eeff
source_anchor: Claude combines related tool calls into one piece of JavaScript, which
  suits jobs that need
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:37+00:00'
  source_content_hash: e336adee7ee29696eeff807ee961958942d377753ca5260a03571e8fc2c0244f
  reading_scope: full_text
---

# Code Mode 支持多家云服务平台

博客介绍，经 Amazon Bedrock、Google Cloud Agent Platform、Microsoft Foundry 或 Claude Platform on AWS 使用 Claude Code 时，可在终端开启 Code Mode，把相关工具调用合并为一段 JavaScript，适合跨文件重复修改等大量调用任务。需升级到2.1.331或更高版本、核对要求，并以指定环境变量启动。

**阅读价值：**为云端部署的 Claude Code 提供批量工具调用方式，减少多文件重复操作中的分散调用。

**证据与限制：**当时属于实验功能，默认关闭且须主动启用；仅覆盖文中列出的云端接入方式，并要求满足版本和其他运行条件。

[原文](https://claude.com/changelog/code-mode-on-cloud-providers)
