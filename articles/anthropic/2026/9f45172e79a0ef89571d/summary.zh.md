---
article_id: 9f45172e79a0ef89571d
source_content_hash: 326a940ff6f23552ebd595b69891fb9214b7d502b6481e06109b6e07061e130b
generated_at: '2026-12-22T05:56:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 326a940ff6f23552ebd5
source_anchor: adds a short note to the system prompt that tells Claude Opus 5.6
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:56:51+00:00'
  source_content_hash: 326a940ff6f23552ebd595b69891fb9214b7d502b6481e06109b6e07061e130b
  reading_scope: full_text
---

# Claude Opus 5.6 与 Sonnet 5.6 改进耗时估算

博客介绍 Claude API 在系统提示中加入一段说明，告知 Claude Opus 5.6 和 Claude Sonnet 5.6 自身的写作速度，使模型对自己工作所需时间的估算更接近实际耗时。该功能当时已在 Claude API 和云平台上启用。

**阅读价值：**了解通过系统提示改善模型自我耗时估算的具体做法，适合使用 API 做长任务规划的开发者参考。

**证据与限制：**内容为简短更新说明，未给出估算精度提升的具体数据；功能状态以博客发布时为准。

[原文](https://claude.com/changelog/better-time-estimates)
