---
article_id: 4ec03078d3169fe59abb
source_content_hash: b786d33a62e48783e9ff05644b3e6977e0b03e13c4d6600c085c1b47143a8eee
generated_at: '2026-12-13T12:37:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b786d33a62e48783e9ff
source_anchor: leading on SWE-bench (72.5%) and Terminal-bench (43.2%)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:32+00:00'
  source_content_hash: b786d33a62e48783e9ff05644b3e6977e0b03e13c4d6600c085c1b47143a8eee
  reading_scope: full_text
---

# Claude 4 发布：Claude Opus 4 与 Claude Sonnet 4

博客介绍 Anthropic 发布 Claude Opus 4 和 Claude Sonnet 4 两款混合推理模型。官方报告 Opus 4 在 SWE-bench Verified 得 72.5%、Terminal-bench 得 43.2%，可连续工作数小时处理长任务；Sonnet 4 在 SWE-bench 得 72.7%，较 Sonnet 3.7 在编码与指令遵循上提升。同时宣布扩展思考中的工具使用（beta）、并行工具调用、记忆文件能力、Claude Code 正式发布（含 VS Code/JetBrains 扩展、GitHub Actions 后台任务和 SDK），以及代码执行工具、MCP connector、Files API、一小时提示缓存四项 API 能力。定价与此前一致：Opus 4 每百万 tokens 输入/输出 $15/$75，Sonnet 4 为 $3/$15。

**阅读价值：**了解两款模型的官方基准成绩、定价与可用渠道（Claude、API、Amazon Bedrock、Vertex AI），以及扩展思考、记忆文件、Claude Code SDK 等功能的具体适用场景；附录中的 TAU-bench 和 SWE-bench 方法说明可用于解读基准数据口径。

**证据与限制：**基准分数为官方自报，其中 TAU-bench 使用了策略附加提示、SWE-bench 高计算分数（79.4%/80.2%）采用并行采样与内部评分模型筛选；客户评价（Cursor、Replit、Block 等）为企业自述，属参考价值。博客发布时的功能与定价不代表当前状态。

[原文](https://www.anthropic.com/news/claude-4)
