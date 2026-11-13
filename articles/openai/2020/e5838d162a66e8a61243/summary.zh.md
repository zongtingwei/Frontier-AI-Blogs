---
article_id: e5838d162a66e8a61243
source_content_hash: 88135c9b69b26aed0007ccc3a6f76a2079716a26c248722cecbcc7a755ea956d
generated_at: '2026-11-13T07:47:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 650c41e2d875e5
source_anchor: Eventually optimizing the reward model actually makes things worse.
validation: schema, Chinese text, exact source anchor, source version
---

# 利用人类反馈学习生成摘要

文章介绍先收集人类对摘要的成对偏好、训练奖励模型，再用强化学习优化摘要生成模型的方法。官方报告，在标注者评价中，13亿参数反馈模型优于120亿参数纯监督模型，且在Reddit上训练后，无需进一步微调即可迁移到CNN/DailyMail新闻摘要。研究还发现，过度优化奖励模型会降低实际摘要质量。

**阅读价值：**提供人类反馈训练的完整研究范式，并展示标注质量管理、长度控制及奖励过度优化检查的重要性。

**证据与限制：**结果依赖特定标注者偏好，胜过数据集参考摘要不等于达到人类最高水平；模型仍会失实或产生偏见，也未与同预算高质量示范训练直接比较。

[原文](https://openai.com/index/learning-to-summarize-with-human-feedback)
