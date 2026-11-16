---
article_id: 766dd334dc161b681a5d
source_content_hash: 5fb2c2886a07d89d2bc4b9bc6bb5d1c38df9b5c96be69a58c8d8ecad94a40389
generated_at: '2026-11-16T11:12:01+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5fb2c2886a07d89d2bc4
source_anchor: Past 20 mins of observed radar are used to provide probabilistic predictions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:01+00:00'
  source_content_hash: 5fb2c2886a07d89d2bc4b9bc6bb5d1c38df9b5c96be69a58c8d8ecad94a40389
  reading_scope: full_text
---

# DGMR用雷达生成未来90分钟降水临近预报

博客介绍深度生成降雨模型DGMR使用过去20分钟雷达观测，概率性生成未来90分钟预报，并生成多种集合情景以表达不确定性；研究采用英国和美国雷达数据。与竞争方法相比，其在中到强降雨上有统计显著改善，英国气象局50多位专家在89%的比较中把该方案列为首选。官方报告样例中，DGMR比PySTEPS和UNet更好地保留环流、强度、结构，并减少模糊。

**阅读价值：**方法及公开数据、验证方案和英国预训练模型可用于临近降水研究，并为水务、农业、航空、应急规划和户外活动的情景评估提供参考。

**证据与限制：**作者明确指出长期预报及罕见、强烈事件的准确性仍需提高；专家首选率来自认知任务评估，不等同于实际防灾或经济收益，个例雷达图也不能代表所有天气和地区。

[原文](https://deepmind.google/blog/nowcasting-the-next-hour-of-rain)
