---
article_id: fdc10e3226e65f8bbe12
source_content_hash: 7c0fa738837cb85f6f7c356c62b77b155a587af76c58aabb793cd24f3dfa7f83
generated_at: '2026-11-13T06:36:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d313c30f7c20f2
source_anchor: our method only captures a fraction of the total computation performed
  by Claude
validation: schema, Chinese text, exact source anchor, source version
---

# 追踪大语言模型的内部思考过程

文章介绍将可解释特征连接成计算回路的方法，并以 Claude 3.5 Haiku 的简单任务研究跨语言概念共享、押韵规划、多步推理、幻觉和越狱等行为。研究通过追踪与干预内部特征，观察到模型会提前规划部分输出，且口头解释有时并不忠实反映内部计算。作者将这些结果视为审计模型机制的概念验证，同时承认方法只能捕捉部分计算，解释回路仍需大量人工。

**阅读价值：**为理解输出文本与内部计算之间的差别提供具体案例，也为模型审计和机制研究提供参考，展示特征干预如何检验部分计算路径。

**证据与限制：**主要证据来自特定模型与短小任务，不能推广为所有模型的完整思维机制；工具可能产生伪影，尚不能可靠解释长篇复杂推理或保证对齐。

[原文](https://www.anthropic.com/research/tracing-thoughts-language-model)
