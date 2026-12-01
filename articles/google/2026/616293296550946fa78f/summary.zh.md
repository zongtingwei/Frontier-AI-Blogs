---
article_id: 616293296550946fa78f
source_content_hash: d651d5ed524c17ef7bae0bbddb02049046a8082315b96c8886708e8da2932113
generated_at: '2026-12-01T04:38:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d651d5ed524c17ef7bae
source_anchor: all three models identified and verified the exact molecule in around
  97% of attempts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:38:23+00:00'
  source_content_hash: d651d5ed524c17ef7bae0bbddb02049046a8082315b96c8886708e8da2932113
  reading_scope: full_text
---

# Mass Spec Skills for Google Antigravity：从质谱图到分子结构的自动鉴定

博客介绍 Google Antigravity 的 Mass Spec Skills，将 Gemini 的化学推理与 matchms、SIRIUS、MAGMa、MetFrag、RDKit 等公开质谱工具及 PubChem、MoNA、GNPS 等数据库结合，自动完成谱库检索、分子式推断、候选结构排序与碎片验证。在 100 个来自 Enamine REAL MS/MS collection in MoNA 的基准谱上，加入 Skills 后三种模型（含轻量的 Gemini 3.8 Flash）的精确匹配率约达 97%，且无网络无 Skills 时各模型准确率低于 4%。博客还以一个负离子模式 MS/MS 谱为例，展示了对 PubChem 845 个同分异构体的评分与碎片路径验证流程。

**阅读价值：**帮助质谱与代谢组学研究者以自然语言驱动端到端谱图解析，获得可审计的候选结构报告，降低对计算工具和编程经验的要求；轻量模型即可达到与前沿模型相当的准确率，可参考其分阶段工作流处理日常谱图预处理、峰注释和异构体比较。

**证据与限制：**准确率数字来自官方在 100 个谱图（每谱三次尝试）上的自报评测，谱库可检索的化合物；无参考谱的全新分子无法由该系统检索或确认结构，只能提供分子式与峰注释作为起点；镜像分子及部分近缘异构体需色谱保留时间、离子迁移或 NMR 等其他测量才能区分；>90% 结构预测准确率为合作方在部分评测中的自报结果，非独立验证。

[原文](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
