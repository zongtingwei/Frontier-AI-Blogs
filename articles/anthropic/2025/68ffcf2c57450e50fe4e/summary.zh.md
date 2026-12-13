---
article_id: 68ffcf2c57450e50fe4e
source_content_hash: 1dc3aab2ed1a424442513af91966b5cab382a7105ca07cbd8cbb9ab312ed9520
generated_at: '2026-12-13T12:37:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1dc3aab2ed1a42444251
source_anchor: an upgrade to Claude Opus 4 on agentic tasks, real-world coding, and
  reasoning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:26+00:00'
  source_content_hash: 1dc3aab2ed1a424442513af91966b5cab382a7105ca07cbd8cbb9ab312ed9520
  reading_scope: full_text
---

# Claude Opus 4.1 发布：编码与推理能力升级

博客介绍 Claude Opus 4.1，为 Claude Opus 4 在智能体任务、真实世界编码和推理方面的升级版本。官方报告 SWE-bench Verified 编码成绩提升至 74.5%，并改进深度研究与数据分析中的细节追踪和智能体搜索能力。当时已向付费 Claude 用户、Claude Code、API、Amazon Bedrock 和 Google Cloud Vertex AI 提供，价格与 Opus 4 相同。

**阅读价值：**可了解该版本在各平台的使用方式（模型 ID claude-opus-4-1-20250805），以及 GitHub、乐天集团、Windsurf 对多文件代码重构和大型代码库精准修正的实测反馈，便于评估是否从 Opus 4 升级。

**证据与限制：**性能数据为官方及合作企业（GitHub、Rakuten、Windsurf）自报结果；部分基准（如 TAU-bench）使用了提示词增补和扩展思考，步骤上限从 30 提高到 100；SWE-bench 中 Claude 报告满分 500 题，而 OpenAI 模型为 477 题子集，对比口径不完全一致。

[原文](https://www.anthropic.com/news/claude-opus-4-1)
