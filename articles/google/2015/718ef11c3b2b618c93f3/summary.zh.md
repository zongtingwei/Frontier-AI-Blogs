---
article_id: 718ef11c3b2b618c93f3
source_content_hash: 6d444e5efe2cbf98c0b8693807039fa11e3192603f802b82d91da158559c83a3
generated_at: '2026-11-16T12:46:58+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6d444e5efe2cbf98c0b8
source_anchor: uses historical time-of-day and day-of-week traffic data to estimate
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:57+00:00'
  source_content_hash: 6d444e5efe2cbf98c0b8693807039fa11e3192603f802b82d91da158559c83a3
  reading_scope: full_text
---

# Google Maps API 推出预测出行时间功能

博客介绍 Google 将消费版 Google Maps 中的预测出行时间功能引入 Maps API。该功能使用历史时段和星期交通数据估算未来某日期的出行时间，并支持可选的 traffic_model 参数，让开发者选择乐观、悲观或 best_guess 三种估计模型，适用于配送调度、恒温器控制、到达时间预估等场景。房地产网站 Redfin 将用 Google Maps Distance Matrix API 改进房屋间驾车时间预测。该功能向 Standard 和 Premium 计划的 Directions 与 Distance Matrix API 开放，JavaScript Maps API 仅限 Premium 计划。

**阅读价值：**为开发者提供基于历史交通数据预测未来出行时间的具体参数与适用场景示例，可用于设计配送调度、到达时间提示等位置类应用。

**证据与限制：**预测基于历史交通数据的估算，未来路况不确定；博客未提供预测准确度的量化数据，Redfin 引语为企业自述。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/predicting-future-travel-times-with-the-google-maps-apis)
