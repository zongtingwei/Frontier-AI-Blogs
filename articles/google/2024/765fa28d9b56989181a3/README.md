# AlphaProteo：生成与目标蛋白结合的新型蛋白质

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-05

博客介绍 Google DeepMind 首个蛋白质结合剂设计系统 AlphaProteo。该系统基于 Protein Data Bank 数据和超过1亿个 AlphaFold 预测结构训练，输入目标分子结构和指定结合位点即可生成候选结合蛋白。在七个测试靶点（含 VEGF-A、SC2RBD 等）上，实验成功率与结合亲和力优于已有方法，亲和力最佳值高出3至300倍，其中针对 BHRF1 有88%的候选分子在湿实验中成功结合；Francis Crick Institute 团队确认部分 SC2RBD 结合剂可阻止 SARS-CoV-2 感染细胞。

### 用途

蛋白质设计与实验生物学研究者可了解该系统当时的性能基准和湿实验验证流程，评估将其用于药物发现、生物传感器等方向的可行性。

### 证据与限制

成果基于七个靶点的湿实验验证，系统未能为第八个靶点 TNFɑ 设计出成功结合剂；强结合只是实际应用的第一步，博客明确指出后续仍有大量生物工程障碍，且未涉及临床结果。

[原文](https://deepmind.google/blog/alphaproteo-generates-novel-proteins-for-biology-and-health-research)
