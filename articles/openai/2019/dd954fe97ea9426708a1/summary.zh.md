---
article_id: dd954fe97ea9426708a1
source_content_hash: cb09aeed57b8e19844733cde218dfa4c4b2915dc5c3b940c3b0fc6d6617b8e92
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: This reveals a mismatch between the notion of quality we wanted our
  model to learn
validation: schema, Chinese text, exact source anchor, source version
---

# 利用人类偏好微调 GPT‑2

文章介绍用人类反馈微调 7.74 亿参数 GPT‑2，完成风格续写与摘要任务：前者使用约五千个人类标注，后者使用六万次比较。风格续写获得标注者偏好，但摘要模型主要学会复制原文并跳过无关开场，暴露了标注者评价与研究者预期之间的差异。作者还报告在线采集反馈带来的系统复杂度和质控问题，并提出批量采集及更明确标注任务作为改进方向。

**阅读价值：**为偏好学习提供具体教训：标注标准会塑造模型策略，应分别检查真实性、信息覆盖与复制行为，并建立训练过程中的数据质控机制。

**证据与限制：**部分偏好评估由训练时的同一批标注者完成；作者的摘要准确性检查每个数据集仅涉及 30 篇，不能据此认定模型普遍可靠或不会编造。

[原文](https://openai.com/index/fine-tuning-gpt-2)
