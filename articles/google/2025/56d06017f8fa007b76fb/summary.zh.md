---
article_id: 56d06017f8fa007b76fb
source_content_hash: 0728e2e86f19300bcb71d3c2bba6ba07a057df77232dcb39d64b676d7692418f
generated_at: '2026-11-16T12:48:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0728e2e86f19300bcb71
source_anchor: we’ve seen a 50% improvement in user satisfaction with responses that
  use larger amounts of sources
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:12+00:00'
  source_content_hash: 0728e2e86f19300bcb71d3c2bba6ba07a057df77232dcb39d64b676d7692418f
  reading_scope: full_text
---

# NotebookLM 聊天功能升级：百万 token 上下文与自定义目标

博客介绍 NotebookLM 聊天的后端升级：基于最新 Gemini 模型，所有方案启用完整的 100 万 token 上下文窗口，多轮对话容量提升超过六倍，自测试以来对使用大量资料的回答的用户满意度提升 50%。聊天会自动从多角度探索资料并综合成单一回答；对话历史将自动保存（下周开始推出），可随时删除，共享笔记本中仅本人可见。同时向所有用户开放自定义聊天目标、语气或角色功能，并给出研究顾问、营销策略师、三视角分析、Game Master 等示例提示词。

**阅读价值：**用户可利用长上下文处理大型文档集合，用配置图标为笔记本设定角色和目标（如严格挑战假设的研究顾问），示例提示词可直接复用；保存的对话历史支持长期项目续接。

**证据与限制：**满意度提升为 Google 自报的内部测试数据；对话历史保存按博客所述将在之后一周陆续推出。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-custom-personas-engine-upgrade)
