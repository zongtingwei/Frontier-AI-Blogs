---
article_id: eb36e05ed6a1a63bd854
source_content_hash: d3e2a319ca32dae1f12c7f0e64a16424d960a2bfc954654c69bf181e5aea9ccb
generated_at: '2026-11-16T15:47:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d3e2a319ca32dae1f12c
source_anchor: CodeGemma 2B and 7B pretrained variants are further trained on an additional
  500 to 1000 billion tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:31+00:00'
  source_content_hash: d3e2a319ca32dae1f12c7f0e64a16424d960a2bfc954654c69bf181e5aea9ccb
  reading_scope: full_text
---

# CodeGemma 模型卡：基于 Gemma 的开放代码模型

该报告介绍 CodeGemma，一组构建于 Gemma 之上的轻量级开放代码模型，均为 decoder-only 的 text-to-text 或 text-to-code 模型。包含三个变体：7B 预训练版（侧重代码补全与生成）、7B 指令微调版（用于代码对话与指令跟随）和 2B 预训练版（用于快速代码补全）。预训练变体在 Gemma 基础上继续训练约 500 至 1000 billion tokens 的数据，主要来自开源数学数据集与合成代码，并采用 FIM（fill-in-the-middle）训练，FIM 率 80%–90%，PSM/SPM 各半，同时使用基于依赖图与单元测试的仓库级打包、以及按语法自然位置切分前后缀等技术。训练使用 TPUv5e、JAX 和 ML Pathways。评测显示：7B-IT 在 HumanEval 上得 56.1（1.1 版 60.4），MBPP 得 54.2（1.1 版 55.6）；2B 的 HumanEval 单行补全为 78.4，多行为 51.4；BabelCode 覆盖 C++、C#、Go、Java、JavaScript、Kotlin、Python、Rust 八种语言，报告称在同等规模开放模型中表现更优。安全方面进行了结构化评估与红队测试，包括内容安全、代表性伤害及针对自主网络攻击能力的专项测试，结果符合内部政策阈值。

**阅读价值：**可用于了解 CodeGemma 各变体的定位（补全、生成、对话、教学）、训练数据处理方法（FIM、仓库级打包）与具体基准分数，便于开发者按补全或对话场景选择合适规模的变体，并复现或对比同类开放代码模型的评测设置。

**证据与限制：**基准分数由 Google 自行评测，依赖 HumanEval、MBPP 等标准测试集，不能直接等同于真实工程场景效果；自然语言能力仅以柱状图形式呈现 7B 模型的对比，报告未给出具体数值；安全评估为厂商内部红队测试与政策对照，细节沿用 Gemma 模型卡的描述；报告未提供完整的风险缓解与失效案例数据。

[原文](https://ai.google.dev/gemma/docs/codegemma/model_card)
