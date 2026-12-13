---
article_id: 9b15778f8aea146b3dfe
source_content_hash: 429ec3760464619e816b25196ab42b15ca3ff3cf36a0c6cced7718fc50d2401a
generated_at: '2026-12-13T12:36:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 429ec3760464619e816b
source_anchor: reduces the token usage from 150,000 tokens to 2,000 tokens—a time
  and cost saving of 98.7%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:50+00:00'
  source_content_hash: 429ec3760464619e816b25196ab42b15ca3ff3cf36a0c6cced7718fc50d2401a
  reading_scope: full_text
---

# 用代码执行方式调用 MCP 提升 agent 上下文效率

博客介绍让 agent 通过代码执行环境以代码 API 形式访问 MCP 服务器，而非直接工具调用。将工具定义为文件树供 agent 按需读取，官方报告一个示例的 token 用量从 150,000 降至 2,000（约节省 98.7%）。中间结果可在执行环境中过滤和转换，敏感数据可经 tokenization 处理而不进入模型上下文，agent 还可将中间状态与可复用代码持久化为文件和 Skills。

**阅读价值：**为构建连接大量 MCP 工具的 agent 提供具体实现模式：按需加载工具定义、在代码中过滤大结果集、用控制流替代多轮工具调用，可作为降低 token 成本和延迟的工程参考。

**证据与限制：**98.7% 节省来自博客中的单个示例（Google Drive 到 Salesforce 场景），非全面基准。博客明确指出代码执行需要安全的沙箱环境、资源限制和监控，带来额外的运维和安全成本。文中 tokenization、Skills 等功能均为博客介绍的设计方案，效果需读者自行验证。

[原文](https://www.anthropic.com/research/code-execution-with-mcp)
