---
article_id: 198d6974de0bd55c65c4
source_content_hash: 8c43ae8f4a4bedbd9666967bdde233a316d26c948b9dc321e7b3748ecd6301ac
generated_at: '2026-11-13T15:48:45+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 8c43ae8f4a4bedbd9666
source_anchor: Ranked preference modeling of complex hierarchies greatly improves
  on imitation learning.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:48:45+00:00'
  source_content_hash: 8c43ae8f4a4bedbd9666967bdde233a316d26c948b9dc321e7b3748ecd6301ac
---

# 以通用语言助手研究对齐：提示、偏好建模与预训练迁移

报告以约1300万至520亿非嵌入参数的语言模型为实验平台，将对齐操作化为有帮助、诚实、无害，比较包含14段示例对话的提示与通过KL散度学习提示条件分布的上下文蒸馏，并用约200项自建比较题、TruthfulQA、毒性检测、代码基准及约6000次人工成对比较评估：这些干预改善多项对齐指标并降低自动毒性评分，大模型的能力损失较小，部分代码任务反而提升，但小模型可能退步。报告进一步发现，排序偏好建模在摘要、HellaSwag及功利主义判断上明显优于模仿学习，而代码正确性等二元任务的两种方法表现接近；利用Stack Exchange、Reddit和Wikipedia编辑数据开展偏好模型预训练，再以少量目标偏好微调，可改善样本效率，二元化预训练相较排序预训练在500及5000对微调样本下平均提高约5及2个百分点。预训练结合偏好损失与语言建模损失有利于迁移，但这些结果属于特定模型和评测中的早期证据，报告未宣称实现完整对齐，人工比较也未清楚区分两个最大模型的能力。

**阅读价值：**为选择提示或上下文蒸馏基线、比较排序与二元监督目标、设计低标注量偏好模型迁移实验提供参考；联合损失、序列结束标记及评测格式的消融可用于排查迁移收益和评分差异。

**证据与限制：**自建HHH评测未充分区分模型能力与对齐，诚实性指标也未按模型实际知识水平校准；自动毒性检测存在标注偏差，人工偏好受评估者训练和任务激励影响。部分代码重排序结果随候选数增加反而变差，提示偏好模型存在稳健性缺陷；对强化学习收益的讨论属于预期，不能当作本报告已完成的策略训练验证或部署安全保证。

[原文](https://arxiv.org/pdf/2112.00861)
