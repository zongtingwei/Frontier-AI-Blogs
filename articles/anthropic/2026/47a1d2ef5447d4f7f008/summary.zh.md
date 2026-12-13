---
article_id: 47a1d2ef5447d4f7f008
source_content_hash: 760b373040fc19bb9231a8b34b0c87585c8ee18c61386b62cac3030ee2c22f1f
generated_at: '2026-12-13T12:35:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 760b373040fc19bb9231
source_anchor: processed over 22,000 surgical cases annually across 14 hospitals,
  with inter-rater reliability reaching 98-99%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:44+00:00'
  source_content_hash: 760b373040fc19bb9231a8b34b0c87585c8ee18c61386b62cac3030ee2c22f1f
  reading_scope: full_text
---

# Carta Healthcare 用 Claude 构建临床数据抽取平台 Lighthouse 的实践

博客介绍 Carta Healthcare 的临床数据抽取平台 Lighthouse，使用 Claude（Amazon Bedrock）把病历转为登记库数据。其核心经验是上下文工程：在运行时为每个数据点组装正确的文档、时间窗口和优先级，例如术前血糖需指定手术开始时间。团队早期 NLP 方案无法复现临床判断，转向 LLM 后在某大型医疗系统一年处理 22,000 多例外科病例，评审者间一致性达 98-99%。

**阅读价值：**为构建医疗文档抽取或类似 AI 生产系统的团队提供参考：如何设计上下文构建流程、建立可定位问题的细粒度评测框架，以及让临床专家通过修改提示词参与迭代，将每个登记库的上线周期从数月缩短到约一周。

**证据与限制：**数据来自厂商自报与官方客户案例，99% 准确率为特定外科病例场景的评审者间一致性指标，不代表其他临床任务或医院的效果；文章为厂商发布的使用案例，缺乏独立验证。

[原文](https://claude.com/resources/articles/carta-healthcare-clinical-abstractor)
