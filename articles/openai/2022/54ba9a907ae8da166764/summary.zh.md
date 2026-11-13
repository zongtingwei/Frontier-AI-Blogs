---
article_id: 54ba9a907ae8da166764
source_content_hash: 21d4a904784b3bdd6cdeb96e94202f82f9cac43576386ef1195b34ec38901934
generated_at: '2026-11-13T06:52:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ece56581aedb48
source_anchor: which simply moves a span of text from the middle of a document to
  its end.
validation: schema, Chinese text, exact source anchor, source version
---

# 高效训练语言模型补全中间文本

这篇研究摘要介绍 fill-in-the-middle（FIM）训练：把文档中间的一段文本移到末尾，使自回归语言模型学习利用上下文补全缺失内容。作者报告，在多种模型规模的困惑度和采样评测中，大比例采用此类数据变换未损害原有从左到右生成能力，并通过消融研究考察变换频率、结构与补全片段选择方法；当时还通过 API 提供模型并发布补全基准。

**阅读价值：**为需要同时支持续写和中间补全的模型训练提供数据构造思路，以及选择训练配置的研究参考。

**证据与限制：**所给页面仅包含摘要，没有具体模型规模、消融数值或最佳参数；默认采用 FIM 是作者建议，其证据范围限于文中所述评测。

[原文](https://openai.com/index/efficient-training-of-language-models-to-fill-in-the-middle)
