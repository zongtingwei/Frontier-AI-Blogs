---
article_id: b2f00612ff97604ee840
source_content_hash: b29d23009db61b32e16811cd1b1612f48893ff3b3c784a6bef0526f41ff9e41a
generated_at: '2026-11-13T08:00:20+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 84ec4a905a8d34
source_anchor: It also modestly improves an LLM's ability to predict which feature
  in a candidate set
validation: schema, Chinese text, exact source anchor, source version
---

# 电路研究进展：2026年5月

文章探讨为何激活样例和直接输出倾向相似的特征，会对模型行为产生不同影响，并提出用结合共激活统计的 TWERA 排名查看下游连接。团队在10组、每组3至5个候选特征中，让 Opus 4.7 预测哪个特征干预会改变回答；提供全部描述信息时，正确特征的平均归一化排名由仅提供激活样例时的0.457降至0.355。颜色回答与模拟勒索情境的干预案例进一步展示了下游连接的辨别价值。

**阅读价值：**为特征解释、干预候选筛选和模型审计提供参考：除了观察特征何时激活，还检查它连接哪些下游计算，以形成更有针对性的行为假设。

**证据与限制：**这是初步研究，候选组数量少且经过特定条件筛选；排名改善不等于预测准确率或完整因果解释。勒索结果来自特定模拟情境下的人工特征干预，不能推断模型在自然使用中普遍具有同类行为。

[原文](https://transformer-circuits.pub/2026/may-update/index.html)
