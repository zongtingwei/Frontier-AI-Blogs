---
article_id: 18816edf464a073a0120
source_content_hash: 7812c7d3d92f03a2f39d086bac011ed8e941945779388b3319bff9ca5c9686c4
source_summary_hash: e968a67c5878885d6d30c45379d5c0609b7c526c8cb8a41e3a0da939694b4261
generated_at: '2026-12-03T01:54:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sonnet 4.5 now leads at 61.4%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:43+00:00'
  input_hash: b13459b9ad6746500b9fa63bac57aaa155c3e52c1232bd3d3ecfe2828e38c310
---

# Introducing Claude Sonnet 4.5

Anthropic released Claude Sonnet 4.5, focused on coding, agentic tasks, and computer use. It scores 77.2% on SWE-bench Verified (10-run average with a 200K thinking budget, 82.0% at high compute) and 61.4% on OSWorld, and the company reports observing the model stay focused on complex multi-step tasks for over 30 hours. Alongside the model, Anthropic released Claude Code checkpoints and a VS Code extension, context editing and memory tools via the API, a Claude Agent SDK built on Claude Code infrastructure, and shipped the model under ASL-3 protections with classifiers for CBRN-related inputs and outputs, calling it its most aligned frontier model to date.

## Practical use

Developers get specific benchmark scores, evaluation configurations, and API pricing ($3/$15 per million tokens); teams building agents can consult the Agent SDK and context management feature documentation.

## Evidence and limitations

Benchmark results and the 'most aligned' claim are Anthropic self-reported, with competitor scores cited from OpenAI and Google public releases; OSWorld and long-task figures are official experiments or observations, and the main SWE-bench score used a specific prompt scaffold.

[Source](https://www.anthropic.com/news/claude-sonnet-4-5)
