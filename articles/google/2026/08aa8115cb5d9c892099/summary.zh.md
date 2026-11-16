---
article_id: 08aa8115cb5d9c892099
source_content_hash: ec729ca402c8ce7c9bb09f3f7c424cc1e411ae716154d7f8e4cbe05f64c30675
generated_at: '2026-11-16T07:26:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ec729ca402c8ce7c9bb0
source_anchor: our watermarked designs matched the hit rate, binding affinity, and
  natural sequence diversity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:26:47+00:00'
  source_content_hash: ec729ca402c8ce7c9bb09f3f7c424cc1e411ae716154d7f8e4cbe05f64c30675
  reading_scope: full_text
---

# SynthID Bio：为 AI 生成的蛋白质和结构嵌入生物水印

博客介绍 SynthID Bio，一种面向合成生物学的水印技术：对蛋白质序列 subtly 引导氨基酸选择，对 AlphaFold 3 预测的 3D 结构微调扩散网络权重，使水印可从数字模型和合成的物理蛋白上检测。湿实验中，基于 AlphaProteo 与带水印版 ProteinMPNN 设计的蛋白结合体在 VEGF-A、SARS-CoV-2 spike RBD 和 PD-L1 三个靶点上，命中率、结合亲和力和序列多样性与未加水印版本相当；结构水印保持预测精度并接近完全可检测。团队还与斯坦福 Hie 实验室和 Arc Institute 合作，将水印整合进 Evo 2，设计的噬菌体基因组在细菌培养早期实验中确认有功能。

**阅读价值：**了解如何在不损害生物功能的前提下为 AI 生成的蛋白序列与结构嵌入可验证水印，可用于 DNA 合成筛查、公共数据库（如 PDB、UniProt、GenBank）提交核查等生物安全场景；官方将开源代码、in vitro 数据和模型权重，研究社区可复用。

**证据与限制：**博客介绍的效果来自官方自报的湿实验验证（三个靶点、7PPA 等示例），结果为概念验证；对故意篡改的鲁棒性仍是待解决的关键挑战；Evo 2 噬菌体水印细节尚待后续技术论文发布。

[原文](https://deepmind.google/blog/introducing-synthid-bio)
