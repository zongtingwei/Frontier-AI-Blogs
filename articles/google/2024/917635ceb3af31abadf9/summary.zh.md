---
article_id: 917635ceb3af31abadf9
source_content_hash: f74973ecd00e8a729c2a95f6b02ab3c419e50aa935b3785af117060b16e548f3
generated_at: '2026-11-16T15:43:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f74973ecd00e8a729c2a
source_anchor: Building upon Gemini's multimodal models, we develop several models
  within the new Med-Gemini family
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:53+00:00'
  source_content_hash: f74973ecd00e8a729c2a95f6b02ab3c419e50aa935b3785af117060b16e548f3
  reading_scope: full_text
---

# Med-Gemini：基于 Gemini 微调的多模态医学 AI 模型技术报告

报告介绍 Google 基于 Gemini 1.5 微调的 Med-Gemini 系列模型，包括 Med-Gemini-2D（处理胸片、CT 切片、病理、皮肤、眼底等 2D 医学图像）、Med-Gemini-3D（利用视频编码处理 3D CT 体数据）和 Med-Gemini-Polygenic（将 7,415 个多基因风险分数编码为图像做疾病风险预测）。训练使用了约 700 万样本、370 万医学图像与病例，主要为自由文本配对数据，覆盖 MIMIC-CXR、UK Biobank 等公开和私有数据集。评测含 22 个数据集、5 类任务，其中 8 个为分布外数据集。专家评估显示 Med-Gemini-2D 的胸片报告生成在 MIMIC-CXR 和 IND1 上分别有 57%/43%（正常/异常）和 96%/65% 的报告被评为“等同或优于”原放射科医生报告，RadGraph F1 达 24.4%，超过此前最佳；Med-Gemini-3D 首次实现基于 LMM 的 3D CT 报告生成，但仅 17% 报告等同或优于原报告，53% 临床可接受；胸片分类和 VQA 在 20 项任务中 17 项超过 SoTA 或基线；Med-Gemini-Polygenic 在 14 项健康结局中的多数 AUC 优于 PRS 线性集合基线，并可零样本泛化到遗传相关疾病。报告明确指出结果尚未达到临床使用所需的性能与安全性。

**阅读价值：**了解医学多模态大模型的微调方法（按 2D/3D/基因组分别训练定制视觉编码器）、临床相关基准设计（含专家评估量表）和报告生成、VQA、分类、基因风险预测的具体评测数字，可作为医学 AI 评测方法与多模态训练策略的参考。

**证据与限制：**评测限于内部模型，部分训练数据（IND1、CXR-US2、CT-US1 等）为私有数据；模型代码和权重不开源；CXR 专家评估由少数放射科医生完成并剔除了评分一致性低的读者；基因组预测的 AUC 因 GWAS 在 UK Biobank 内完成而属于性能上界；3D CT 报告生成仅评测 92 例非对比头颈部 CT，且模型只访问单一序列；MIMIC-CXR 标签经过修订，与其他工作的数字不完全可比；报告结果为回顾性研究，不能直接推断临床有效性。

[原文](https://arxiv.org/pdf/2405.03162)
