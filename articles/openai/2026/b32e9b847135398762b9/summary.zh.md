---
article_id: b32e9b847135398762b9
source_content_hash: 85ec49130c708f22bfde3857bc83545bea73054d823a2dff2a6375f8ef9f2d8a
generated_at: '2026-12-19T06:31:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 85ec49130c708f22bfde
source_anchor: create a production-ready agent in a single API call by specifying
  the task, model, tools, and environment
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:08+00:00'
  source_content_hash: 85ec49130c708f22bfde3857bc83545bea73054d823a2dff2a6375f8ef9f2d8a
  reading_scope: full_text
---

# OpenAI Agents API 公测介绍

OpenAI 发布 Agents API 公共测试版，开发者可通过单次 API 调用指定任务、模型、工具和环境创建 agent，由 OpenAI 托管与 Codex 相同的 harness 和基础设施。运行环境可选 OpenAI 托管沙箱、自建基础设施或 Blaxel、Cloudflare、E2B、Modal、Vercel 等合作伙伴的沙箱。内置上下文自动压缩（compaction）、按需加载工具定义的 tool search、程序化工具调用（支持并行与链式调用）以及多 subagent 并行协作能力，harness 由开源 Codex 代码库提供。

**阅读价值：**适合需要在云端长时间运行 agent 的开发者：无需自建编排与上下文管理逻辑，即可配置 CPU/GPU/内存、VPC 部署、文件与密钥存储等选项；可参考 GitHub 公开的 Codex 代码库了解 harness 核心逻辑，并通过 quickstart 快速接入。

**证据与限制：**该 API 在博客发布时处于公测阶段，OpenAI 表示将根据反馈迭代后再进入正式可用版本；公测期无额外 API 费用，但 token 和工具使用按定价页计费；文中性能收益（如降低 token 用量）为官方描述，未附第三方评测数据。

[原文](https://openai.com/index/introducing-the-agents-api)
