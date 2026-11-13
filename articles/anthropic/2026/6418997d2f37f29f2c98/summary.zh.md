---
article_id: 6418997d2f37f29f2c98
source_content_hash: a9cb15a3fe7afff38ecb6dad17d6204b9f8fce0a5f954bc2ce2d43064c6d2777
generated_at: '2026-11-13T06:45:16+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 99a951c69ef723
source_anchor: our default recommendation is to start with the most intelligent generally
  available model
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 模型详解：如何为具体工作选择模型

文章按能力、速度和成本介绍 Mythos／Fable、Opus、Sonnet 与 Haiku，并建议通常先用最智能的通用可用模型建立质量基线，再调整推理投入或测试较小模型。选型应综合任务难度、延迟、访问限制和单任务成本，而非仅比较 token 单价。文章还介绍让低成本执行模型按需咨询强模型的顾问策略，并强调使用真实生产任务的自定义评估作最终判断。

**阅读价值：**提供从质量基线到成本优化的选型流程，适合设计模型路由实验、比较不同推理投入设置及评估多模型协作。

**证据与限制：**这是供应商选型建议，较大模型单任务成本更低并非普遍保证；顾问策略的量化示例限于所述 SWE-bench Pro 配置，不能直接外推至其他工作负载。

[原文](https://claude.com/resources/articles/claude-models-explained-choosing-the-best-model-for-your-use-case)
