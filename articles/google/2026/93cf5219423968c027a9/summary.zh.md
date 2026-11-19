---
article_id: 93cf5219423968c027a9
source_content_hash: 9b32d3cfb1b0988027f410b9d75de969cc42997691bb26fdfdf13b1f5a422655
generated_at: '2026-11-19T03:45:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9b32d3cfb1b0988027f4
source_anchor: a long-running product agent from Google Labs that connects to your
  codebase and live metrics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:03+00:00'
  source_content_hash: 9b32d3cfb1b0988027f410b9d75de969cc42997691bb26fdfdf13b1f5a422655
  reading_scope: full_text
---

# Google Labs 发布 Stitch Loop：面向产品上线后持续优化的长时运行代理

博客介绍 Stitch Loop，一个连接代码库与实时产品指标的长时运行产品代理，通过 GitHub 集成、180 多个集成、自定义 MCP 服务器或本地上传获取产品上下文。每个循环按建议、方案、构建、反思四步运行，在云端沙箱写代码并开 GitHub PR，需人工批准后才合并。内置安全（结合 Gemini 4 Carbon 与 CodeMender）、延迟、可访问性三个默认循环，支持自定义循环与 Slack 集成。

**阅读价值：**了解如何为编码代理补充上线后的持续维护能力，包括循环工作流的四步机制、通过 Stitch CLI 和 MCP 与现有代理协作的方式，以及安全、延迟、可访问性等开箱即用的优化场景。

**证据与限制：**内容为官方发布博客，属产品介绍；waitlist 刚开放、Google AI Ultra 用户优先，实际效果与可用性以正式上线为准。产品性能和安全修复效果均为官方自述，无第三方评测。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-loop)
