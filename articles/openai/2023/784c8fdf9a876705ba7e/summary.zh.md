---
article_id: 784c8fdf9a876705ba7e
source_content_hash: e1ab7cf558255adee0f94be06950c22deea7ffc98eb3184c705ba040aecd2b4f
generated_at: '2026-11-13T07:45:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: faec2119e898da
source_anchor: We use GPT‑4 to automatically write explanations for the behavior of
  neurons in large language models
validation: schema, Chinese text, exact source anchor, source version
---

# 用语言模型解释语言模型中的神经元

文章介绍用 GPT‑4 自动生成神经元行为的自然语言解释并评分，公开了 GPT‑2 全部 307,200 个神经元的解释、分数及相关工具。研究发现，迭代修改解释、增强解释模型能力及调整被解释模型的激活函数可以改善评分，但绝大多数解释仍得分较低。该方法描述的是输入文本与神经元激活之间的关系，尚不能揭示完整计算机制或可靠发现欺骗行为。

**阅读价值：**为自动化可解释性研究提供可复用的数据和评分工具，可用于比较解释方法、定位难以解释的网络部分。

**证据与限制：**评分依赖模型判断；高分解释也可能只是相关性描述，无法说明下游作用，且可能无法泛化到分布外文本。方法计算开销较大。

[原文](https://openai.com/index/language-models-can-explain-neurons-in-language-models)
