---
article_id: bfd0435f20ca355dd154
source_content_hash: 449ab577a43cf7198238c722119faa813bb8a1bdc5445df40966abaae6618c0a
generated_at: '2026-11-16T11:20:50+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 449ab577a43cf7198238
source_anchor: we looked at the 670 stars that were already known to host two or more
  exoplanets.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:50+00:00'
  source_content_hash: 449ab577a43cf7198238c722119faa813bb8a1bdc5445df40966abaae6618c0a
  reading_scope: full_text
---

# 用机器学习搜索 Kepler 数据，发现两颗系外行星

博客介绍研究者用逾1.5万个已标注 Kepler 信号训练 TensorFlow 模型，区分行星与星斑、双星等产生的信号，在未见过的测试信号上取得96%的分类正确率。团队随后搜索670颗已知拥有至少两颗系外行星的恒星，报告发现 Kepler 80g 和 Kepler 90i；后者使 Kepler 90 成为当时首个已知的太阳系外八行星系统。

**阅读价值：**展示从标注信号分类到限定恒星样本搜索的工作流程，可为大规模天文观测数据中的候选信号筛选提供方法参考。

**证据与限制：**96%是测试信号分类正确率，不是新行星发现率；实际搜索限于670颗已知多行星宿主恒星，文中未详述测试集构成及新行星验证流程。

[原文](https://blog.google/innovation-and-ai/products/hunting-planets-machine-learning)
