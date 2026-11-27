---
article_id: 616293296550946fa78f
source_content_hash: afce103eb4e0e3103c4ba1fe2f92ad2af5c5e6c889ff52f0697b760881c60466
generated_at: '2026-11-27T02:36:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: afce103eb4e0e3103c4b
source_anchor: With the Mass Spec Skills added, all three models identified and verified
  the exact molecule in around 97% of attempts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-27T02:36:30+00:00'
  source_content_hash: afce103eb4e0e3103c4ba1fe2f92ad2af5c5e6c889ff52f0697b760881c60466
  reading_scope: full_text
---

# Mass Spec Skills for Google Antigravity：从串联质谱图推断分子结构

博客介绍 Google Antigravity 的 Mass Spec Skills，将 Gemini 的化学推理与 SIRIUS、MAGMa 等公开质谱工具及 PubChem 等化学数据库查询结合，自动化串联质谱（MS/MS）的谱库检索、分子式推断、候选结构排序与碎片验证。在 100 个 MoNA Enamine REAL 基准谱上，使用技能后三款模型（含轻量 Gemini 3.8 Flash）的精确识别率约达 97%，且每轮生成 token 数下降约五分之一至近四倍。

**阅读价值：**了解用自然语言驱动 agent 完成谱图预处理、公式推断、同分异构体排序与碎片证据报告的完整工作流，适合代谢组学、天然产物与药物发现中批量注释未知谱图；示例展示了通过尿素键诊断性中性丢失排除高评分错误候选的验证过程。

**证据与限制：**准确率来自官方在 100 个有参考谱图的化合物上的评测，属自报结果；轻量模型达到同等准确率仅限该基准。镜像分子、部分同分异构体及不在数据库中的新分子无法仅凭 LC-MS/MS 谱图确认，需保留时间、离子迁移率或 NMR 等其他测量。

[原文](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
