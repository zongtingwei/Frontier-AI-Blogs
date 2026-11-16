---
article_id: 8329dd3b62ec39a9f88c
source_content_hash: 775226338422903f599af49dcd0553e7831c41580ef8cb7202e623bfadccc99f
generated_at: '2026-11-16T11:06:27+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 775226338422903f599a
source_anchor: our latest AlphaFold system achieves a median score of 92.4 GDT overall
  across all targets
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:27+00:00'
  source_content_hash: 775226338422903f599af49dcd0553e7831c41580ef8cb7202e623bfadccc99f
  reading_scope: full_text
---

# AlphaFold2 在 CASP14 上破解蛋白质折叠难题

博客宣布 AlphaFold 最新版本被 CASP14 评审方认定为蛋白质折叠问题这一 50 年生物学重大挑战的解决方案。在 CASP14 盲测中，AlphaFold 在全部目标上取得 92.4 GDT 的中位数成绩，平均误差约 1.6 埃，最难的非模板（free-modelling）类别中位数也达 87.0 GDT。系统采用基于注意力的神经网络，利用多序列比对和残基对表示迭代推理蛋白质的空间图，训练数据来自约 17 万个 PDB 已知结构，计算量约为 16 块 TPUv3 运行数周。

**阅读价值：**解释 AlphaFold2 的方法框架、CASP14 成绩与置信度机制，可帮助了解计算结构预测如何补充实验测定，尤其对难结晶的膜蛋白等类别。

**证据与限制：**准确性基于 CASP14 盲测评测，并非对所有蛋白都完美；博客当时尚未发表同行评审论文，对蛋白复合物、与 DNA/RNA 相互作用等问题仍未解决；SARS-CoV-2 预测（ORF3a、ORF8）当时刚获实验确认。

[原文](https://deepmind.google/blog/alphafold-a-solution-to-a-50-year-old-grand-challenge-in-biology)
