---
article_id: 64510e405cf637dde150
source_content_hash: 480f3d1becc4e98a2ad9c375b7bc0ccdf8740924f4669a5f6c9433167a645ed5
generated_at: '2026-11-13T07:05:36+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 24fb6b8e276cde
source_anchor: Server-side compaction keeps long runs moving by managing the context
  window and compressing conversation history automatically.
validation: schema, Chinese text, exact source anchor, source version
---

# Shell、Skills 与上下文压缩：长时间运行智能体的实践技巧

文章介绍如何结合 Skills、shell 与服务端上下文压缩，让智能体持续完成数据处理、文件更新和应用开发。Skills 按需加载可复用流程，shell 提供执行环境，压缩机制帮助维持长任务连续性；实践建议涵盖明确技能触发条件、加入反例和模板、复用容器及保存交付物。安全设计强调组织与请求两层网络白名单，以及通过 domain_secrets 注入凭据，并以 Glean 的特定评测展示技能组织方式的影响。

**阅读价值：**可作为长任务智能体的工程设计清单，用于改善流程复用、上下文管理、文件交付和受控网络访问。

**证据与限制：**Glean 的准确率与延迟改善来自特定工作流，不能推广为所有智能体的预期收益；技能与上下文压缩也不保证结果正确或执行完全确定。

[原文](https://developers.openai.com/blog/skills-shell-tips)
