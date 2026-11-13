---
article_id: 9e8fa1a69e9ead62f7d3
source_content_hash: 6fd93f1009cf966fed6e383ab6d5ca1a34ee97b43fc8b02dc09c928df3f02b25
generated_at: '2026-11-13T15:28:04+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 6fd93f1009cf966fed6e
source_anchor: 'HealthBench Professional contains 525 physician-authored tasks spanning
  three clinician-facing use cases:'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:28:04+00:00'
  source_content_hash: 6fd93f1009cf966fed6e383ab6d5ca1a34ee97b43fc8b02dc09c928df3f02b25
---

# HealthBench Professional：基于医生实际对话任务的医疗大模型评测

报告介绍HealthBench Professional，从医生测试ChatGPT for Clinicians的15,079个候选案例中筛选525项任务，覆盖诊疗咨询、写作与文书、医学研究，每项对话及评分标准均经至少三名医生分三个阶段编写、审查和裁定；困难案例占比相对候选池提高约3.5倍，36.4%的任务来自刻意对抗测试。评测由GPT-5.4逐项判断带正负权重的标准，并校正最终回答长度，主要模型比较每题采样八次；人类基线由熟悉相应专科的医生在不限时、可联网但不使用AI的条件下撰写，官方报告当时产品系统得分59.0，基础GPT-5.4为48.1，医生基线为43.7。产品系统的优势主要体现在写作与文书及困难对抗案例，诊疗咨询相较基础GPT-5.4没有显著提升，医学研究相较带浏览工具的GPT-5.4也无显著差异；这些分数衡量经过困难样本富集、长度校正的对话回答质量，并非诊疗准确率、日常使用成功率或改善患者结局的临床证据。

**阅读价值：**可作为医疗对话系统评测设计的参考，复用多医生审核、任务专属评分标准、困难案例分层和回答长度校正方法；按用途比较基础模型、浏览工具和产品系统，有助于确定机构部署前需要重点验证的工作流。

**证据与限制：**案例来自特定产品开发测试，并针对近期OpenAI模型的失误进行筛选，不能代表自然临床任务分布，也会影响跨模型比较。评分依赖模型裁判，长度惩罚在超长回答上的适用性有限；不同用途和专科的难度构成不一致。报告未覆盖电子病历集成、机构特定约束或真实患者结局，官方内部评测实现未公开，外部复现参考实现并非官方完整实现。

[原文](https://arxiv.org/pdf/2604.27470v1)
