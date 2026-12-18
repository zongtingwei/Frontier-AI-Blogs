---
article_id: 65ffab8a128a67b3a12f
source_content_hash: 2ad205506a745c629ace3b2fcb63be2f31af1e141613408c1dbde49e8b69ccef
generated_at: '2026-12-18T01:56:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2ad205506a745c629ace
source_anchor: we found that GPT‑4 provides at most a mild uplift in biological threat
  creation accuracy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:32+00:00'
  source_content_hash: 2ad205506a745c629ace3b2fcb63be2f31af1e141613408c1dbde49e8b69ccef
  reading_scope: full_text
---

# 构建LLM辅助生物威胁创建风险的早期预警评估系统

OpenAI介绍了其Preparedness Framework下的生物风险评估蓝图：100名参与者（50名博士级生物学专家与50名修过大学生物课的学生）被随机分为仅用互联网的对照组和可用互联网加GPT-4（专家组使用无拒答的研究专用版）的实验组，完成Gryphon Scientific设计的对应生物威胁创建五个阶段的任务。结果显示准确率均分提升为专家0.88、学生0.25，完整性提升专家0.82、学生0.41，创新、用时和自评难度无明显差异，但均未达到统计显著；该评估只测信息获取，不涉及威胁的实际物理构建，也未测试新型威胁的创建。

**阅读价值：**了解如何用人类参与者对照实验设计AI生物风险“绊线”评估，包括任务设计、盲评评分规则、防止信息危害的筛选与安全措施，以及统计显著性与风险阈值设定的方法论讨论，可用于AI滥用风险评估的方法参考。

**证据与限制：**样本仅100人且学生组偏高学历（中位年龄25），统计功效受限；实验限时5小时、模型无工具使用、仅个体参与；专家使用的是不对公众开放的研究专用GPT-4，结果未必适用于公开模型；所得提升未达统计显著，结果仅表明可能存在轻度信息获取提升，属研究参考价值，不构成因果关系或实际威胁能力的证明。

[原文](https://openai.com/index/building-an-early-warning-system-for-llm-aided-biological-threat-creation)
