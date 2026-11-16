---
article_id: 9c57623ef609667de3c2
source_content_hash: 8ed556ba956b84ae24dc736447a550e6b04bd2b8caa21e32af07f7d28a84c72b
generated_at: '2026-11-16T11:08:05+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8ed556ba956b84ae24dc
source_anchor: run your custom scripts before or after every tool call the agent makes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:05+00:00'
  source_content_hash: 8ed556ba956b84ae24dc736447a550e6b04bd2b8caa21e32af07f7d28a84c72b
  reading_scope: full_text
---

# Gemini API 托管智能体新增 3.6 Flash 默认模型、环境钩子与预算控制

博客介绍 Gemini API 托管智能体的更新：antigravity-preview-05-2026 智能体默认运行 Gemini 3.6 Flash，可用 agent_config.model 显式选择 3.5 Flash-Lite 等模型；环境钩子（environment hooks）通过 .agents/hooks.json 在每次工具调用前后运行自定义脚本，支持正则匹配、拒绝调用和 HTTP 处理器；此外还有免费层访问、max_total_tokens 预算控制（达到上限返回 incomplete 且可继续）、定时触发的 cron 调度，以及可列出和删除沙箱会话的 Environments API。

**阅读价值：**开发者可为智能体工具调用加入安全门禁和自动格式化脚本，控制多轮自主任务的 token 消耗，用触发器自动化周期任务并主动清理沙箱。

**证据与限制：**模型与定价信息为博客发布时的官方报告；客户案例（OffDeal）为自述用法，效果未经独立验证。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api-3-6-flash-hooks)
