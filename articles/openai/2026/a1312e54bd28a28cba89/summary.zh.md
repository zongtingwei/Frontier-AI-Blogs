---
article_id: a1312e54bd28a28cba89
source_content_hash: 8770edcacf59a4dc350ee7119c436248f448647ef8901f9d4873d1872673cd68
generated_at: '2026-11-13T06:57:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 981f46b368a80c
source_anchor: These tests measured how often the model gave the intended safe response
validation: schema, Chinese text, exact source anchor, source version
---

# 帮助 ChatGPT 更好识别敏感对话中的上下文

文章介绍针对自杀、自伤及伤害他人风险的安全更新，通过训练模型识别逐步出现的线索，并用短期保留、用途受限的事实性安全摘要衔接不同对话。官方报告，在模拟高风险情境的内部评测中，长单次对话的安全响应表现分别提升50%和16%，跨对话评测也有改善。摘要不用于一般个性化或长期记忆，目标是在必要时拒绝危险细节、缓和局面或引导支持。

**阅读价值：**有助于理解跨轮次与跨会话安全上下文的设计，以及安全摘要在用途、保留时间和事实性上的约束。

**证据与限制：**结果衡量内部模拟场景中的预期安全响应，不代表真实世界伤害减少或临床疗效；文中未给出完整基线、误报率及具体保留期限。

[原文](https://openai.com/index/chatgpt-recognize-context-in-sensitive-conversations)
