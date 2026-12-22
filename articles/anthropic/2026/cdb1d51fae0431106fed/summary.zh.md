---
article_id: cdb1d51fae0431106fed
source_content_hash: cf1d988500f3afbb9111be17dee98d60358a60c93820f4073f87a18d4cfd4e6f
generated_at: '2026-12-22T07:17:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cf1d988500f3afbb9111
source_anchor: the cheapest, fastest, and most capable small model we’ve ever released
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T07:17:10+00:00'
  source_content_hash: cf1d988500f3afbb9111be17dee98d60358a60c93820f4073f87a18d4cfd4e6f
  reading_scope: full_text
---

# Claude Haiku 5.5 发布：小型低价高速模型及配套定价调整

博客介绍 Claude Haiku 5.5，定位为面向高吞吐、成本敏感任务（如摘要、压缩、数据库查询、分类）的小型模型，官方报告其运行成本平均比 Haiku 4.5 低约 75%（10 万 token 以内请求低 90%），并首次为 Haiku 系列提供可调节 effort 设置。基准测试方面，官方数据显示 OSWorld 2.1（离线子集）72.4%、Terminal-Bench 4.0 为 39.2%、Humanity's Last Exam（无工具）45.9%。同期官方还将 Sonnet 5.5 缓存读取降价 50%（每百万 token 0.10 美元），并为 Max、Ultra、Team 订阅者提供每月 API 额度。

**阅读价值：**帮助开发者在选型时对比 Haiku 5.5 与 Haiku 4.5、GPT-6 Luna、Sonnet 5.5 的基准数据和价格差异；了解其在子代理、客户支持、浏览器使用等场景的适用范围，以及迁移方式（模型名 claude-haiku-5-5，可部署于 AWS、Google Cloud、Azure）。

**证据与限制：**性能数据为 Anthropic 自报的基准评测结果，企业反馈（如 HubSpot 92.8% CRM 任务得分、延迟下降 30% 等）为早期测试自报数据，非独立验证；博客未列 Haiku 5.5 的具体绝对定价，仅描述相对降幅；Haiku 5.5 tokenizer 更新导致每任务 token 略多，成本计算已计入该因素。

[原文](https://www.anthropic.com/claude-haiku-5-5)
