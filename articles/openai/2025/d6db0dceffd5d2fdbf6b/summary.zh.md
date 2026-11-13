---
article_id: d6db0dceffd5d2fdbf6b
source_content_hash: 4e229f001241c6a593bf36dc21ba1f7e354642a4aeaf3fef20c66cee812b293c
generated_at: '2026-11-13T15:31:12+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 4e229f001241c6a593bf
source_anchor: To grade the 220 open-sourced gold subset, we conducted blinded expert
  pairwise comparisons,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:31:12+00:00'
  source_content_hash: 4e229f001241c6a593bf36dc21ba1f7e354642a4aeaf3fef20c66cee812b293c
---

# GDPval：评估 AI 完成真实经济价值任务的能力

报告提出 GDPval，依据美国行业增加值、职业薪酬与数字化任务占比，选取9个行业的44种职业，由平均具有14年经验的专业人士构建1,320项任务，经过自动筛查和平均五次人工审查，并公开包含请求与参考文件的220项精选子集。评估采用职业专家盲评比较模型与人工交付物，当时 Claude Opus 4.1 表现最佳，47.6%的交付物获评优于或持平于人工成果，视觉排版较突出，GPT-5 则在准确性和遵循指令方面较强；提高推理投入、补充上下文及改进智能体执行流程均有帮助，提示模型检查渲染结果等措施使人工偏好胜率提高5个百分点。实验性自动评分器与专家的一致性约66%，低于专家之间的71%；纳入人工审核及失败后重做的情景估算中，GPT-5 尝试一次再由人工补救的速度和成本改善比值分别为1.12和1.18，体现潜在工作流收益，但不构成实际企业生产率或就业替代的证据。

**阅读价值：**可用公开任务比较模型处理文档、表格和演示材料的交付质量，并参考专家成对评分、格式错误分析与审核成本模型，设计需要人工验收的知识工作评估。

**证据与限制：**任务以明确给定上下文的一次性数字交付为主，不覆盖体力劳动、复杂人际协作及大量隐性知识；模型工具配置不同，输出风格也可能影响盲评。效率收益来自情景计算，人工完成时间包含自报估计，且未计入灾难性错误成本；自动评分存在偏好偏差，220项中有12项不适用。

[原文](https://arxiv.org/pdf/2510.04374)
