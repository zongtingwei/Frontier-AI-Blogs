---
article_id: a207e3d1845eeec95975
source_content_hash: 0ab496624f4ea624ebc5500ba0386d89836b893507c045558088da070bfc2cec
generated_at: '2026-11-16T11:13:02+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 0ab496624f4ea624ebc5
source_anchor: Perspective scores comments based on their similarity to other comments
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:13:02+00:00'
  source_content_hash: 0ab496624f4ea624ebc5500ba0386d89836b893507c045558088da070bfc2cec
  reading_scope: full_text
---

# Project Respect：减少AI对LGBTIQ+身份表达的误判

博客介绍，Perspective API依据评论与已标记有毒评论的相似度识别网络辱骂，但训练数据多样性不足时，可能把含“gay”“lesbian”或“transgender”的正面表述误判为负面。Google因此创建Project Respect，收集LGBTIQ+群体及支持者的多样化正面身份陈述并计划开放数据集；网站于3月上线，项目还前往悉尼、奥克兰和旧金山的Pride活动收集全球范围的数据。

**阅读价值：**开发者可将这类多样化陈述用于毒性检测模型的训练和偏差检查，尤其可测试正面身份词是否被错误关联为骚扰内容。

**证据与限制：**文章提出的是改善训练的设想，未给出开放数据集的规模、模型评测指标或误判下降结果，因此不能据此认定Perspective已消除相关偏差。

[原文](https://blog.google/innovation-and-ai/products/fairness-matters-promoting-pride-and-respect-ai)
