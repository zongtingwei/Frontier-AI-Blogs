---
article_id: 6b6da161f579178d268c
source_content_hash: caf3ded237ce75ad25aa50a5d42b6ac5bd4f1b6cf5df5e96de9c8601673405f3
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: Claude caches frequently used context between API calls, reducing costs
  and latency for long prompts.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 提示缓存：复用长上下文以降低成本与延迟

文章介绍通过提示缓存，在多次 API 调用间复用长文档、示例、代码库摘要或对话上下文，以减少重复输入带来的成本和首个 token 延迟。官方称长提示场景成本最高降低90%、延迟最高降低85%，并列出图书问答、多示例提示及多轮对话案例；当时缓存写入价格比基础输入价格高25%，读取为基础价格的10%。页面更新注明 Anthropic API 已正式提供该功能，两个云平台处于预览阶段。

**阅读价值：**适合判断具有稳定重复上下文的应用是否值得采用缓存，并结合写入溢价、读取折扣和复用频率估算成本收益。

**证据与限制：**最高降幅与案例数据不代表所有请求，收益取决于上下文长度和复用方式；正文保留早期公测描述，与更新状态并存，价格和模型范围均为历史信息。

[原文](https://claude.com/resources/articles/prompt-caching)
