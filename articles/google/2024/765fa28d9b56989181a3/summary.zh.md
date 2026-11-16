---
article_id: 765fa28d9b56989181a3
source_content_hash: e07cdce082800f3dbe8af3a4739b4b3c8a1b50066aae840c6cbc57a69f1f3d57
generated_at: '2026-11-16T11:05:47+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e07cdce082800f3dbe8a
source_anchor: 3 to 300 times better binding affinities than the best existing methods
  on seven target proteins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:47+00:00'
  source_content_hash: e07cdce082800f3dbe8af3a4739b4b3c8a1b50066aae840c6cbc57a69f1f3d57
  reading_scope: full_text
---

# AlphaProteo：生成与目标蛋白结合的新型蛋白质

博客介绍 Google DeepMind 首个蛋白质结合剂设计系统 AlphaProteo。该系统基于 Protein Data Bank 数据和超过1亿个 AlphaFold 预测结构训练，输入目标分子结构和指定结合位点即可生成候选结合蛋白。在七个测试靶点（含 VEGF-A、SC2RBD 等）上，实验成功率与结合亲和力优于已有方法，亲和力最佳值高出3至300倍，其中针对 BHRF1 有88%的候选分子在湿实验中成功结合；Francis Crick Institute 团队确认部分 SC2RBD 结合剂可阻止 SARS-CoV-2 感染细胞。

**阅读价值：**蛋白质设计与实验生物学研究者可了解该系统当时的性能基准和湿实验验证流程，评估将其用于药物发现、生物传感器等方向的可行性。

**证据与限制：**成果基于七个靶点的湿实验验证，系统未能为第八个靶点 TNFɑ 设计出成功结合剂；强结合只是实际应用的第一步，博客明确指出后续仍有大量生物工程障碍，且未涉及临床结果。

[原文](https://deepmind.google/blog/alphaproteo-generates-novel-proteins-for-biology-and-health-research)
