---
article_id: 0e2563a2d6c6d9592839
source_content_hash: f30ea63173e599dbf4c933df0ec7f96b950700cda387552560d5c106e3bd0441
generated_at: '2026-11-16T11:12:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f30ea63173e599dbf4c9
source_anchor: Our evaluations show that Ithaca achieves 62% accuracy in restoring
  damaged
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:37+00:00'
  source_content_hash: f30ea63173e599dbf4c933df0ec7f96b950700cda387552560d5c106e3bd0441
  reading_scope: full_text
---

# Ithaca：协作修复、定位并断代古希腊铭文

DeepMind 与威尼斯、牛津和雅典的高校合作，在 Nature 论文中介绍 Ithaca，可同时修复残缺铭文、推断来源地并辅助断代；官方评估为修复准确率 62%、来源地准确率 71%，断代落在真实区间前后 30 年内。模型以词和字符共同输入并采用稀疏自注意力，还提供候选修复、84 个地区的概率、年代分布和显著性图。参与实验的历史学家单独修复准确率为 25%，借助 Ithaca 后达 72%；对 withheld 法令重训测试的平均预测为公元前 421 年，接近较新的重估。

**阅读价值：**为金石学提供可解释的人机协作流程；博客当时还介绍免费交互版、开源代码、预训练模型和 Colab 笔记本，便于研究者、教育者与博物馆人员使用或二次研究。

**证据与限制：**指标来自特定古希腊铭文数据与实验，预测仍需历史学家判断，不能视为普遍适用或确定断代；法令测试依赖留出重训及新基准，其他古语言版本当时仍在开发。

[原文](https://deepmind.google/blog/predicting-the-past-with-ithaca)
