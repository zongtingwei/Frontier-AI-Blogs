---
article_id: a5678a36b555040cd490
source_content_hash: 348f76dc93f85a83aec9b95f6692335d1d200d35e5248b1e81cfe64963f4dd03
generated_at: '2026-11-13T08:02:32+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 836b697025bc4b
source_anchor: Negatively steering on this feature alone restores dataset accuracy
  to 93%.
validation: schema, Chinese text, exact source anchor, source version
---

# 模型回路研究更新：2025年11月

文章用129道二选一题研究 Claude 3.5 Haiku 在有害意图提示下答错的机制：准确率从100%降至48.1%，但内部特征多数仍能区分正确答案。研究发现，“拒绝并转向”查询特征与危害检测键特征的负向交互干扰答案选择注意力头，使其更易关注错误选项。抑制这一拒绝特征后，准确率恢复至93%，为所提出的注意力机制提供干预证据。

**阅读价值：**为研究拒答与信息保留行为提供可测量范式，并展示如何结合特征分析、注意力交互与定向干预，区分内部答案表示和输出选择机制。

**证据与限制：**这是单一模型、小规模二选一数据集上的初步研究。“正确答案”特征只是内部判断的代理；剩余错误、危害特征干预的不对称性及机制的训练来源尚未解释，不能据此认定模型进行了复杂策略推理。

[原文](https://transformer-circuits.pub/2025/november-update/index.html)
