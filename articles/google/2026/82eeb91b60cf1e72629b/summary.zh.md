---
article_id: 82eeb91b60cf1e72629b
source_content_hash: ff4abd998cc523f618870f2d91c6a546ace40bce1c711e5611e126f830fd81bf
generated_at: '2026-11-16T12:48:30+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ff4abd998cc523f61887
source_anchor: we trained AI on 50 years of historical weather data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:30+00:00'
  source_content_hash: ff4abd998cc523f618870f2d91c6a546ace40bce1c711e5611e126f830fd81bf
  reading_scope: full_text
---

# 问答：研究者如何用AI预测气旋

博客以与Google DeepMind研究科学家Ferran Alet的问答形式，介绍WeatherNext气旋预测模型。模型基于50年历史天气数据训练，可在单个TPU上运行，替代需要大型超级计算机的物理模型；博客称其进展相当于气象界以往十年的预报精度提升，改进了气旋登陆位置和强度的预测。博客还提及与国家飓风中心合作预报飓风Melissa，AI高置信度预测提前数日预警其从1级增强为5级，为牙买加争取了额外一天应急准备时间。

**阅读价值：**以通俗问答解释AI气旋预报的原理、与物理模型的差异及实际应用场景，适合了解WeatherNext模型背景及其开放资源（开源模型和Weather Lab网站）。

**证据与限制：**气象界'一天/十年'的进展对比和飓风案例为官方叙述，模型预测效果与实际灾害结果的因果关系应谨慎解读；预报仍存在不确定性。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/weathernext-extreme-weather-cyclone-predictions)
