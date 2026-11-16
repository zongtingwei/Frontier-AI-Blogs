---
article_id: b62b685490df6c2ca549
source_content_hash: 8381caa3d0b8e3d7df9b798e063f6eef22470cc4d6aa2afc69c6149d91c82aa4
generated_at: '2026-11-16T15:43:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8381caa3d0b8e3d7df9b
source_anchor: we introduce Med-Gemini, a family of highly capable multimodal models
  that are specialized in medicine
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:39+00:00'
  source_content_hash: 8381caa3d0b8e3d7df9b798e063f6eef22470cc4d6aa2afc69c6149d91c82aa4
  reading_scope: full_text
---

# Med-Gemini 医学多模态模型技术报告

报告介绍 Med-Gemini，一套基于 Gemini 1.0/1.5 微调的医学专用多模态模型家族，包含 Med-Gemini-L 1.0（自训练结合网络搜索，推理时采用基于不确定性的迭代搜索策略）、Med-Gemini-M 1.0/1.5（多模态微调）和 Med-Gemini-S 1.0（用定制编码器处理原始 12 导联心电图）。在 14 个医学基准、25 个任务上评测，10 个取得新最优结果：MedQA (USMLE) 准确率 91.1%，超过 Med-PaLM 2 约 4.6%；7 个多模态基准上较 GPT-4V 平均相对提升 44.5%；长上下文任务（长 EHR“大海捞针”检索、医学视频问答）仅用上下文学习即达到或接近最优。专家重标注发现 MedQA 约 7.4% 题目存在缺信息、标注错误或歧义，过滤后准确率可升至约 91.8%。在就诊小结、转诊信生成等任务上，临床评审认为模型输出多数优于或相当于人类专家；多模态诊断对话为定性演示。报告强调这些为基准与研究性结果，部署到真实临床前需严格验证。

**阅读价值：**了解医学领域大模型微调的具体技术路线（自训练搜索集成、不确定性引导检索、专用信号编码器、长上下文链式推理）及其在各医学基准上的量化表现；MedQA 重标注方法可用于评估医学基准的数据质量问题；长 EHR 与手术视频任务展示了上下文学习无需微调的应用方式。

**证据与限制：**结果来自 Google 自报的基准评测与专家偏好比较，非临床对照试验；多模态对话和手术视频应用仅为定性示例，报告明确指出真实环境部署需进一步研究；GeneTuring 部分模块准确率为 0%，长 EHR 检索精度（0.77）低于启发式基线（0.85），CVS 评估低于监督式 ResNet3D 基线；模型代码与权重未开源。

[原文](https://arxiv.org/pdf/2404.18416)
