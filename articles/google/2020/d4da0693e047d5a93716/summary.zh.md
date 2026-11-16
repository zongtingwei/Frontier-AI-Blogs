---
article_id: d4da0693e047d5a93716
source_content_hash: 59265a537cd0fbf7ca72838506d69b3ce49b130e66636ca58a832e83c1641ea4
generated_at: '2026-11-16T11:12:01+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 59265a537cd0fbf7ca72
source_anchor: We achieved a high degree of accuracy when predicting the physical
  properties of a protein structure
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:01+00:00'
  source_content_hash: 59265a537cd0fbf7ca72838506d69b3ce49b130e66636ca58a832e83c1641ea4
  reading_scope: full_text
---

# AlphaFold：用人工智能预测蛋白质三维结构

博客介绍CASP13版AlphaFold：从遗传序列预测氨基酸残基间距离分布和化学键角度，再把概率组成结构评分。完整结构通过两种方式搜索，一是用生成网络提出新片段并反复替换，二是对整条蛋白链的评分做梯度下降。官方报告该系统在CASP13参赛团队中排名第一，CASP组织者称其在计算预测能力上取得“前所未有的进展”，并公开了该版本代码。

**阅读价值：**便于理解序列到距离、角度再到三维结构的技术路线，并可据当时公开代码学习或复现CASP13结果。

**证据与限制：**这些是CASP13计算预测与自报结果，不是湿实验或临床验证；疾病研究、药物发现、蛋白设计和污染物降解均为潜在用途，博客明确称可量化影响仍需更多工作。

[原文](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery-2020)
