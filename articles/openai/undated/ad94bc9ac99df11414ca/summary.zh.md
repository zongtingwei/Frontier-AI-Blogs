---
article_id: ad94bc9ac99df11414ca
source_content_hash: cc50efcb5be27d284aee093a104b51a25784245c4b5a4ef1a5c15a3a61cb5df2
generated_at: '2026-11-13T15:47:47+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: cc50efcb5be27d284aee
source_anchor: Enabling browsing for GPT-4o led to a modest improvement in accuracy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:47+00:00'
  source_content_hash: cc50efcb5be27d284aee093a104b51a25784245c4b5a4ef1a5c15a3a61cb5df2
---

# BrowseComp：面向浏览智能体的高难度信息检索基准

报告介绍 BrowseComp，包含1266道由人工编写的事实检索题，以多个约束反向描述人物、事件或作品，要求持续浏览和调整搜索路径才能找到简短答案，再由模型判断预测与参考答案是否语义等价；构建时检查当时模型能否解答、简单搜索是否直接命中，并对部分题目开展人工限时验证。人工尝试的1255题中，29.2%被报告为解出，其中86.4%的答案与参考一致；当时 GPT-4o 无浏览和有浏览的准确率分别为0.6%和1.9%，o1 为9.9%，Deep Research 为51.5%，但后者接受过面向此类任务的训练，且浏览模型仍存在明显置信度校准问题。增加单次浏览计算量可提升成绩，每题生成64份候选后，按最高自报置信度选答案的 Best-of-N 优于多数投票和置信度加权投票；这些结果支持其用于研究困难检索与计算预算的关系，但不能代表日常查询、长篇回答或歧义处理能力。

**阅读价值：**可用于比较浏览智能体的搜索坚持能力、策略调整和推理能力，并评估单次计算预算、并行采样与答案聚合的收益；同时提醒评测者分别报告正确率与置信度可靠性。

**证据与限制：**题目经过针对当时模型的难度筛选，分布不代表真实用户请求；反向构题无法保证参考答案穷尽所有有效答案，评分依赖模型语义判断。人工参与者并非专业调查人员，Deep Research 的针对性训练也限制了跨模型比较的解释；报告另记载审查后删除了21道存在格式、歧义或答案问题的题目。

[原文](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf)
