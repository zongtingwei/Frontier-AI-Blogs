---
article_id: ebc5821a44c45c7a5386
source_content_hash: 574583f339c9ad0023bdcbe3ac9b37d5bd487e1fdac0698e972b086ed2f90f7a
generated_at: '2026-11-16T11:07:26+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 574583f339c9ad0023bd
source_anchor: gains more than a full day (24 hours) of lead time advantage for predicting
  cyclone tracks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:26+00:00'
  source_content_hash: 574583f339c9ad0023bdcbe3ac9b37d5bd487e1fdac0698e972b086ed2f90f7a
  reading_scope: full_text
---

# WeatherNext：AI 模型在气旋预报上取得突破

发表于《Nature》的论文显示，Google 的 WeatherNext AI 模型在预测气旋路径、强度和风结构上达到最先进水平：三天预报的精度相当于以往模型只能对未来两天提供的水平，平均多出超过24小时的提前量，按过去20年趋势约等于十年气象进步。模型单一网络同时预测路径与强度，仅使用28x28公里分辨率数据（比传统模型粗100倍），基于 Functional Generative Networks 生成1,000成员集合预报，单次15天预报在 TPU 上不到一分钟。模型在2025年飓风季协助美国国家飓风中心预报飓风 Melissa 的快速增强与牙买加登陆。

**阅读价值：**气象研究者和预报机构可了解单模型统一气旋路径与强度预报的技术路线、训练数据构成（约20TB大气数据加近5,000个历史风暴的 IBTrACS 数据库），并使用已开源的代码与权重及 WeatherNext 2-mini 的 Colab 示例。

**证据与限制：**精度结论基于2023至2024年历史气旋的回溯评估，实际预报效果以各国气象机构官方发布为准；模型在低分辨率下为何如此准确仍是未解研究问题；官方天气预警仍需以本地气象部门为准。

[原文](https://deepmind.google/blog/weathernext-ai-model-achieves-breakthrough-in-forecasting-cyclones)
