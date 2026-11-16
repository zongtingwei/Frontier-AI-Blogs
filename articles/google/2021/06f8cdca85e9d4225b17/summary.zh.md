---
article_id: 06f8cdca85e9d4225b17
source_content_hash: 2f39604839023e3640bde844d6c22be9039e1edcf06ca96b1e49f3bd6686f987
generated_at: '2026-11-16T11:06:27+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2f39604839023e3640bd
source_anchor: Our results show that the identified shooting strategies of different
  groups are statistically distinct.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:27+00:00'
  source_content_hash: 2f39604839023e3640bde844d6c22be9039e1edcf06ca96b1e49f3bd6686f987
  reading_scope: full_text
---

# 用 AI 推进足球运动分析

博客介绍 DeepMind 与利物浦足球俱乐部合作发表于 JAIR 的论文，提出结合计算机视觉、统计学习与博弈论的足球分析路线图，并构想自动视频助理教练（AVAC）系统。示例结果包括：用 Player Vectors 对超 1.2 万个点球的射手聚类后进行博弈论分析，发现不同群体射门策略在统计上显著不同；以及用 ghosting 轨迹模型分析防守球员的替代跑位。

**阅读价值：**为想进入体育分析领域的研究者梳理三大技术方向、公开数据集（如 StatsBomb、SoccerNet）及 IJCAI 2021 相关研讨会，可作为领域入门路线图。

**证据与限制：**点球分析基于历史数据的相关性结论，博客称仅为建议参考，不构成因果或直接战术效果；AVAC 为设想系统而非已部署产品。

[原文](https://deepmind.google/blog/advancing-sports-analytics-through-ai-research)
