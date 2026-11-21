---
article_id: 93cf5219423968c027a9
source_content_hash: 7baccbc6fa28c82e6cfa46cb9b65f28c0e14f10958e722578e86035670c76f87
generated_at: '2026-11-21T03:16:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7baccbc6fa28c82e6cfa
source_anchor: a long-running product agent from Google Labs that connects to your
  codebase and live metrics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:16:28+00:00'
  source_content_hash: 7baccbc6fa28c82e6cfa46cb9b65f28c0e14f10958e722578e86035670c76f87
  reading_scope: full_text
---

# Google Labs 发布 Stitch Loop：面向产品持续优化的长期运行代理

Google Labs 在博客介绍 Stitch Loop，一个连接代码库与实时指标、持续运行的代理，用于在产品上线后持续发现并修复问题。它通过 180 多个集成、自定义 MCP 服务器或本地上传接入产品上下文，按建议、方案、构建、复盘四步循环工作，在云端沙盒写代码并提交 GitHub PR，合并前需人工审核。内置安全、延迟、无障碍三个默认循环：安全循环结合 Gemini 4 Carbon 与 DeepMind 的 CodeMender 扫描漏洞，也可创建自定义循环如提升结账转化。

**阅读价值：**了解该产品的工作流程与集成方式，可作为编码代理的服务层或经 Slack 使用 @stitch 获取每日洞察摘要；有意者可加入全球候补名单，Google AI Ultra 用户优先。

**证据与限制：**内容为 Google 官方产品发布博客，属产品自述，无第三方评测或实际效果数据；当时以候补名单形式开放，实际可用性与性能未经验证。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-loop)
