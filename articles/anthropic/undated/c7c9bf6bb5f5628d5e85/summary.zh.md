---
article_id: c7c9bf6bb5f5628d5e85
source_content_hash: 71a1db82672a7b6bada7e16e74c044ed572b25ea2db5bfddedb8de600a387643
generated_at: '2026-11-13T15:09:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 71a1db82672a7b6bada7
source_anchor: Claude 3 Opus produces arguments that don't statistically differ in
  their
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:17+00:00'
  source_content_hash: 71a1db82672a7b6bada7e16e74c044ed572b25ea2db5bfddedb8de600a387643
---

# Anthropic报告：测量语言模型的说服力

该报告介绍Anthropic开发的语言模型说服力评测方法。实验让参与者先对一个较少极化的新兴政策议题（如情感AI伴侣是否应受监管）表达1至7分的支持度，阅读一篇约250词的支持性论证后再次评分，以评分变化作为说服力指标。结果显示，Claude 3 Opus生成的论证在改变参与者观点方面与人类所写论证无统计学显著差异，人类论证略更具说服力；同时报告观察到跨代际的缩放趋势，即每一代新模型的说服力评分都高于前代。报告还讨论了研究说服力的伦理与实验设计局限，并公开了实验数据。

**阅读价值：**可用于了解大规模语言模型说服力评测的具体实验设计（单轮对话、前后态度评分差），以及2024年4月时Anthropic各代模型说服力的比较结果；公开数据可供研究者复用和构建类似评测。

**证据与限制：**实验仅涉及单轮对话中的短篇书面论证和较少极化的议题，无法完全反映真实世界中的说服过程；报告明确指出在真实环境中研究AI生成虚假信息的说服风险在伦理上不可行，因此结果不能直接外推到实际滥用场景。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/5f5bf833a83e4c85550768e8b16ff282f268d7a3.pdf)
