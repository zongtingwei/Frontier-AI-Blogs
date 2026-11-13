---
article_id: 16e5e83b6544701468c6
source_content_hash: 5fb35c2d1ad11bec5e7d1e045ddcc4faf20277b67f8b1860933ff64fd5941095
generated_at: '2026-11-13T15:38:55+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 5fb35c2d1ad11bec5e7d
source_anchor: We show that active learning leads to a 2.6× improvement in the data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:38:55+00:00'
  source_content_hash: 5fb35c2d1ad11bec5e7d1e045ddcc4faf20277b67f8b1860933ff64fd5941095
---

# 逐步验证：数学推理中过程监督与结果监督的比较报告

报告比较按推理步骤提供反馈的过程监督奖励模型（PRM）与仅依据最终答案训练的结果监督奖励模型（ORM）：大规模实验从GPT-4微调，固定答案生成器，通过各步骤正确概率的乘积为解答评分，并从多个候选中选择最高分答案，未用强化学习改进生成器。研究收集并发布PRM800K，过滤后的训练数据约含80万条步骤标签、7.5万份解答，主要标注至首个错误步骤；由于将原MATH测试集中的4500题纳入训练，评估仅使用另外随机留出的500题，每题从1860份候选解答中选择时，PRM、ORM及多数投票的正确率分别为78.2%、72.4%和69.6%。为控制大规模实验训练数据不同的混杂因素，报告另用大型PRM为小模型提供合成监督，在相同训练样本上仍观察到过程监督优势，并估计优先标注高分错误解答的主动学习将数据效率提高约2.6倍，但这一估计来自小规模替代实验，数学领域之外的适用性仍未确定。

**阅读价值：**为数学解答验证器设计提供可参考的步骤标签、整份解答评分和候选筛选方法；公开数据及同样本监督对照有助于研究错误定位、标注效率与推理时搜索预算之间的关系。

**证据与限制：**78.2%是大量候选搜索后的最终答案正确率，并非单次生成准确率或全部推理步骤正确率。大规模PRM与ORM训练集的规模、分布均不同，小规模消融依赖模型生成标签；预训练及MathMix中的测试题污染无法完全排除，报告也未验证强化学习训练或广泛领域的安全收益。

[原文](https://arxiv.org/pdf/2305.20050)
