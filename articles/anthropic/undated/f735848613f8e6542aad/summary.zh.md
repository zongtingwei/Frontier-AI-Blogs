---
article_id: f735848613f8e6542aad
source_content_hash: ee8188bd97aecdccae25a8cf0467ac0f61d628eaf380ec118b626bb8370bc0b6
generated_at: '2026-11-13T07:55:32+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fad05032248fc8
source_anchor: We stress that in today’s models, this capacity is highly unreliable
  and context-dependent
validation: schema, Chinese text, exact source anchor, source version
---

# 大语言模型中涌现的内省觉察能力

研究通过向模型内部激活注入概念向量，检验自我报告是否与内部状态存在因果联系，而非仅凭对话判断内省能力。实验发现，部分模型能识别注入概念、区分内部表征与输入文本，并利用先前激活判断预填输出是否出自自身；Claude Opus 4 和 4.1 总体表现较强，在适当层与强度下，注入识别成功率约为两成。模型也能按指令调节部分概念表征，但这些能力高度不可靠且依赖情境。

**阅读价值：**为研究模型自我报告的可信度提供干预实验与对照设计参考，也帮助区分功能性内省、输出推断和未经验证的体验描述。

**证据与限制：**概念注入是人工情境，结果对提示、层位置和强度敏感；元认知表征未获直接证明，跨模型差异也存在混杂因素。研究不证明模型具有人类式自我意识或主观体验。

[原文](https://transformer-circuits.pub/2025/introspection/index.html)
