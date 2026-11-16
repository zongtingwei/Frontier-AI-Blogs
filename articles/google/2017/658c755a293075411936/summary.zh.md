---
article_id: 658c755a293075411936
source_content_hash: 404d5c36511f9766dc5f5cac728af74d569bcea66621c3e48d8529eff394145a
generated_at: '2026-11-16T11:12:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 404d5c36511f9766dc5f
source_anchor: Perspective reviews comments and scores them based on how similar
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:57+00:00'
  source_content_hash: 404d5c36511f9766dc5f5cac728af74d569bcea66621c3e48d8529eff394145a
  reading_scope: full_text
---

# Perspective：用机器学习识别有毒评论

Google与Jigsaw当时推出早期技术Perspective，通过API为评论的“毒性”评分。模型依据人工标注的数十万条评论学习，可经新样本和用户纠正改进；出版方可据此辅助人工审核、提示评论者或让读者排序。《纽约时报》合作测试旨在加快其日均11,000条评论的审核，并扩大当时仅约10%文章开放评论的范围。

**阅读价值：**为新闻平台设计人机协同审核、实时写作提示和评论排序提供了具体方案，也列出合作测试的运营规模。

**证据与限制：**技术仍在开发，首个模型针对英语有毒语言；博客未给出识别准确率或讨论质量改善的量化结果。72%、近半、近三分之一及约1.4亿美国人等骚扰数据来自所引报告，并非Perspective效果。

[原文](https://blog.google/innovation-and-ai/products/when-computers-learn-swear-using-machine-learning-better-online-conversations)
