---
article_id: 04958f51f1b6df81fe4e
source_content_hash: 4345848f2be97b638ed701dbfe182d2ffb4b108897f0322e16564abca8bcdc04
generated_at: '2026-11-16T11:12:52+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4345848f2be97b638ed7
source_anchor: These neural networks take a description of the Go board as
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:52+00:00'
  source_content_hash: 4345848f2be97b638ed701dbfe182d2ffb4b108897f0322e16564abca8bcdc04
  reading_scope: full_text
---

# AlphaGo结合树搜索与深度网络攻克围棋

AlphaGo将高级树搜索与12层策略网络、价值网络结合，先用3000万个人类专家着法训练，使人类走法预测率达57%，此前纪录为44%，再通过自我对弈和强化学习发现策略。官方报告它在与其他程序的500局中仅负1局，并于前一年10月以5比0击败欧洲冠军樊麾，成为首个击败职业围棋选手的程序；当时计划3月挑战李世石。

**阅读价值：**文章清楚区分模仿人类着法与自我对弈强化学习，可作为理解策略网络、价值网络和树搜索如何协同解决超大搜索空间问题的历史案例。

**证据与限制：**结果只证明当时围棋对弈表现，并依赖大量计算和Google Cloud Platform；气候建模、疾病分析等现实用途仅为未来设想，不能由棋类胜利推断已实现。

[原文](https://blog.google/innovation-and-ai/products/alphago-machine-learning-game-go)
