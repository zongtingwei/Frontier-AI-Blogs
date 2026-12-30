---
article_id: b8397818825a87be97b9
source_content_hash: 5c9886ec71113826d837293feb6a58aa18782d4702370f578d814ea1153cdafd
generated_at: '2026-12-30T03:11:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5c9886ec71113826d837
source_anchor: most of the advice in this post came from repeatedly optimizing our
  internal tool implementations with Claude Code
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-30T03:11:53+00:00'
  source_content_hash: 5c9886ec71113826d837293feb6a58aa18782d4702370f578d814ea1153cdafd
  reading_scope: full_text
---

# 与 agent 协作为 agent 编写高效工具：方法与设计原则

博客介绍 Anthropic 为 MCP 等 agent 系统编写工具的方法：先搭建快速原型并连接 Claude Code 或 Claude Desktop 测试，再基于真实世界用例生成评测任务（任务需配可验证的响应，可附预期的工具调用），用简单 agentic 循环程序化运行评测并收集准确率、运行时间、调用次数、token 消耗与错误等指标，随后把评测记录交给 Claude Code 批量分析并改进工具。官方报告称基于内部工作区评测、用 held-out 测试集验证，总结了选择合适的工具、命名空间分组、返回有意义上下文、token 效率优化与提示工程工具描述等原则。

**阅读价值：**为 MCP 服务器或 API 工具开发者提供一套评测驱动的工具改进流程和具体设计规则，可用于诊断工具调用错误、减少上下文浪费并提升 agent 任务完成率。

**证据与限制：**结论来自 Anthropic 内部工作流评测，效果因 LLM、任务与命名方式而异；博客建议命名方案和响应结构需依各自评测选定，token 上限等参数可能随模型更新而变化。

[原文](https://www.anthropic.com/research/writing-tools-for-agents)
