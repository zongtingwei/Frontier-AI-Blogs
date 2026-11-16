---
article_id: cbccb25840e4d676116d
source_content_hash: ec434149083994f0e0245283fa514c91a82faff32719e9af9e4f19fd3bd10e5c
generated_at: '2026-11-16T11:06:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ec434149083994f0e024
source_anchor: our model's 5-day cyclone track prediction is, on average, 140 km closer
  to the true cyclone location
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:10+00:00'
  source_content_hash: ec434149083994f0e0245283fa514c91a82faff32719e9af9e4f19fd3bd10e5c
  reading_scope: full_text
---

# Weather Lab：AI 热带气旋预测实验平台与 NHC 合作

博客介绍 Google DeepMind 与 Google Research 发布的 Weather Lab 交互网站，其中基于随机神经网络的新实验性气旋模型可预测气旋的形成、路径、强度、大小和形状，生成 50 种可能情景，最多提前 15 天。该模型同时训练于全球再分析数据集和过去 45 年近 5000 个观测气旋的专用数据库；在 2023–2024 年北大西洋与东太平洋测试中，其 5 天路径预测平均比 ECMWF 的 ENS 更靠近真实位置 140 公里，相当于 ENS 3.5 天预报的精度；强度预测优于 NOAA 的 HAFS 区域模型平均误差。平台与美国国家飓风中心（NHC）合作进行科学验证，CIRA 评估认为其路径与强度技巧与最佳业务模型相当或更高。

**阅读价值：**了解全球低分辨率模型擅长路径、区域高分辨率模型擅长强度这一权衡，以及单一 AI 模型如何同时改进两者；平台提供两年以上历史预测供下载回测，可用于气象研究与外部评估。

**证据与限制：**Weather Lab 是研究工具，实时预测来自仍在开发中的模型，非官方预警，官方预报需参考当地气象机构；内部评估基于 NHC best-tracks 与 2023–2024 测试年份，2025 飓风季实时验证尚待确认；博客为官方自报结果。

[原文](https://deepmind.google/blog/how-were-supporting-better-tropical-cyclone-prediction-with-ai)
