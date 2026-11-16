---
article_id: 9d3c68e410bbdc70860f
source_content_hash: 359a4cbb154b851abbf59e5411516d540c8138c5440069a4d458be45f9ba542c
generated_at: '2026-11-16T12:54:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 359a4cbb154b851abbf5
source_anchor: we’ve managed to reduce the amount of energy we use for cooling by
  up to 40 percent
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:10+00:00'
  source_content_hash: 359a4cbb154b851abbf59e5411516d540c8138c5440069a4d458be45f9ba542c
  reading_scope: full_text
---

# DeepMind 用机器学习将 Google 数据中心冷却能耗降低 40%

博客介绍 DeepMind 与 Google 数据中心团队合作，利用数据中心数千个传感器的历史数据（温度、功率、泵速、设定点等）训练深度神经网络集合，预测平均未来 PUE 以及未来一小时的温度和压力，以在运行约束内推荐优化动作。在真实数据中心的测试中，该系统持续实现冷却能耗降低 40%，折算整体 PUE 开销降低约 15%，并创下该站点最低 PUE 纪录。官方当时计划更广泛推广并发布相关论文，还提出可用于电厂转换效率、半导体制造能耗等方向。

**阅读价值：**了解用机器学习优化数据中心冷却的具体方法（PUE 预测、神经网络集合）、实测结果及潜在应用场景。

**证据与限制：**结果来自 Google 自家单一数据中心的实测，其他中心与厂商适用性需验证；当时仅为测试与计划推广阶段，细节论文尚未发布。

[原文](https://blog.google/company-news/outreach-and-initiatives/environment/deepmind-ai-reduces-energy-used-for)
