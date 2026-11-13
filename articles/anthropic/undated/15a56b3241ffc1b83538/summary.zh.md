---
article_id: 15a56b3241ffc1b83538
source_content_hash: 298d474daef08cb249c97cd5b2ae74f33d419b762de96b00129a411079acca25
generated_at: '2026-11-13T15:48:45+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 298d474daef08cb249c9
source_anchor: We found that language models exhibit similar (or worse) inaccuracies
  and racial biases as COMPAS.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:48:45+00:00'
  source_content_hash: 298d474daef08cb249c97cd5b2ae74f33d419b762de96b00129a411079acca25
---

# 大型生成模型的可预测性、突现能力与部署风险

报告结合既有研究与新增实验，区分总体损失随数据、算力和参数规模平滑改善、特定能力突然提升，以及输入领域和输出内容开放这四项特征，指出总体性能可预测并不意味着具体行为或部署后果可预测；所引GPT-3三位数加法结果中，准确率从小于60亿参数模型的不足1%，升至130亿参数模型的8%和1750亿参数模型的80%。新增MovieLens零样本评分实验中，最大模型RMSE为0.94，优于0.98的基线但未达到当时约0.82的最佳水平；COMPAS少样本实验中，520亿参数模型准确率为63%，低于COMPAS的66%，提示中不含或包含种族信息时，黑人对白人的假阳性率比分别为1.5和2.21。报告另用1000条提示、每条25次生成及自动毒性评分，观察到控制提示毒性后输出毒性随规模增加，并提出扩大公共研究算力、持续红队测试、完善评测与审计等建议，同时强调司法数据测量偏差和自动评分局限使这些结果不能直接代表现实危害程度。

**阅读价值：**可用于区分规模定律预测、具体任务评测和社会风险证据，帮助设计同时覆盖平均性能、群体差异与开放式交互的评估方案；公共算力、红队测试和治理建议属于研究与政策参考，报告未验证其实施效果。

**证据与限制：**实验针对当时特定模型、数据集与提示设置，不能推出所有模型都具有相同规模趋势。COMPAS数据存在测量偏差，有限公平性指标不能概括司法影响，作者明确反对将语言模型用于再犯预测；自动毒性检测也可能带有群体偏差，其分数变化与人的感受关系尚不明确。算力历史分析存在采样偏差，推荐性能的规模外推并非实测结果。

[原文](https://arxiv.org/pdf/2202.07785)
