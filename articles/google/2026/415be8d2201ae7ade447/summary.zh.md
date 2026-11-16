---
article_id: 415be8d2201ae7ade447
source_content_hash: 9b274128ea923e0c815678fe1fd33b5385638e7910efe4a06906937f7d376678
generated_at: '2026-11-16T15:42:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9b274128ea923e0c8156
source_anchor: Earth AI, an interoperable family of geospatial AI models orchestrated
  by a customizable
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:34+00:00'
  source_content_hash: 9b274128ea923e0c815678fe1fd33b5385638e7910efe4a06906937f7d376678
  reading_scope: full_text
---

# Earth AI 技术报告：地理空间基础模型与 Gemini 跨模态推理

报告介绍 Earth AI：一套涵盖影像（Remote Sensing Foundations）、人口（Population Dynamics Foundations）与环境（天气、洪水、气旋模型）的地理空间基础模型家族，以及用 ADK 构建的 Gemini 驱动 Geospatial Reasoning Agent。影像方面，RS-SigLIP2 在零样本分类和跨模态检索多个公开基准上达到先进水平，RS-OWL-ViT-v2 在 DOTA/DIOR 零样本 mAP 达 31.83%/29.39%，加 30 个标注样本的 FLAME 少样本后升至 53.96%/53.21%，RS-Global MTP 在 FMoW 分类 81.70%、FLAIR 分割 65.72%、DIOR 检测 85.50%。人口方面，嵌入扩展至 17 国并新增按月时序版本；四变量空间插值平均 R² 为 0.85，跨国外推（预测法国）优于 IDW/RBF 基线，动态嵌入在 COVID-19、流感和 RSV 急诊就诊外推任务上一致优于 2023 年 7 月的静态嵌入。模型组合带来增益：AlphaEarth+Population Dynamics 预测 20 项 FEMA 风险指数平均 R² 0.60（单独均为 0.54），预测 21 项 CDC 健康指标平均 R² 0.60。Agent 在 100 题问答评测中总分 0.82±0.02，高于无自定义工具的 Gemini 2.5 Pro（0.50）；在 10 个危机响应提示（评分量表评估）上平均 Likert 得分 0.87 对 0.38。

**阅读价值：**可用于了解多模态地理空间基础模型的训练方法（Gemini 合成字幕、MAE+多任务预训练、图神经网络人口嵌入）、模型组合的实证收益，以及地理空间 Agent 的架构设计与评测方式；报告还给出 FEMA、CDC、霍乱预测、飓风损毁预测等具体实验设置和数值结果。

**证据与限制：**主要结果来自 Google 自建基准与公开数据集上的回顾性评测；飓风 Ian 损毁预测为单事件单提前期分析，数据存在严重类别不平衡与标注噪声；人口嵌入外部验证多为第三方合作项目，部分在撰写中；危机响应评测仅 10 个提示且依赖评分量表和自动评分器，报告承认未充分测试分布外查询与工具编排失败场景；影像模型目前限于高分辨率 RGB，未覆盖时序下游任务；报告本身为学术预印本（arXiv），非经同行评审。

[原文](https://arxiv.org/pdf/2510.18318)
