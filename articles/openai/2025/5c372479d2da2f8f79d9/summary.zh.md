---
article_id: 5c372479d2da2f8f79d9
source_content_hash: cde41316795eeacd25d44735a928fee3598c399e0b02d88338378cdc038dcfc8
generated_at: '2026-11-13T15:32:41+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: cde41316795eeacd25d4
source_anchor: The BrowseComp dataset was collected purely by human trainers.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:32:41+00:00'
  source_content_hash: cde41316795eeacd25d44735a928fee3598c399e0b02d88338378cdc038dcfc8
---

# BrowseComp：评估浏览智能体持续搜索能力的高难度基准

报告提出包含1,266道题的BrowseComp，由人工从已有事实反向构造多重约束问题，要求答案简短、稳定且有证据支持，并通过既有模型作答、简单搜索及部分人工限时尝试筛选难题，再用模型判断预测答案与参考答案是否语义等价，重点考察事实判断、持续浏览和搜索策略调整能力。报告中的GPT-4o无浏览与有浏览准确率分别为0.6%和1.9%，o1为9.9%，Deep Research为51.5%；人工尝试的1,255题中，29.2%被报告解出，其中86.4%的答案与参考答案一致，因此人工解出率不能直接等同于模型准确率。增加单次浏览计算量可提升表现，每题生成64份候选后采用多数投票、置信度加权或最高置信度选择也能改善结果，后者表现最佳；但浏览模型仍存在较高置信度校准误差，而且Deep Research接受过针对这类任务的训练，结果需结合训练条件理解，不能直接外推到日常查询或长篇研究报告质量。

**阅读价值：**可用于比较浏览智能体寻找冷僻事实、整合多条线索和调整搜索路径的能力，并评估浏览预算与多次采样策略的收益；其短答案评分设计也为构建易核验的检索评测提供参考。

**证据与限制：**题目刻意偏向困难检索，不代表真实用户查询分布，也不评估长答案组织、需求消歧或多模态交互。反向出题无法保证参考答案穷尽所有有效答案，模型评分依赖参考答案；人工参与者并非专业调查人员，相关结果不能视为人类能力上限。

[原文](https://arxiv.org/pdf/2504.12516)
