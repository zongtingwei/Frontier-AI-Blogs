---
article_id: ba0fcf4e325b4115c73c
source_content_hash: 29c36f463151cc6bcc4fcb0fe015ab762a387234fc5e6c007e38c54759735a2c
generated_at: '2026-11-16T07:17:30+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 29c36f463151cc6bcc4f
source_anchor: Alongside the million-letter DNA sequence, it uses the target biological
  condition as input
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:17:30+00:00'
  source_content_hash: 29c36f463151cc6bcc4fcb0fe015ab762a387234fc5e6c007e38c54759735a2c
  reading_scope: full_text
---

# AlphaGenome 2：预测细胞类型与状态特异的 DNA 变异效应

博客介绍的 AlphaGenome 2 将百万碱基 DNA 序列与组织、细胞类型或状态共同作为输入，基于人和小鼠的整体及单细胞数据训练，涵盖逾1.07亿个细胞档案，预测基因表达、染色质可及性及 DNA 甲基化等读出。官方报告，在涵盖28种原代免疫细胞类型的 TenK10K 评测中，其因果变异识别率为30%，对照为16%；基因效应方向识别率为43%，对照为23%。模型还可利用新单细胞表达数据表征细胞状态，无需重新训练即可预测。

**阅读价值：**可为 GWAS 候选变异、靶基因及作用细胞的筛选提供参考；利用跨模态预测补充未测量的分子读出，辅助安排后续验证实验。

**证据与限制：**上述数字属于官方报告的模型评测结果，适用范围受评测数据与条件限制；IBD 相关 ETS2 案例是对既有研究发现的计算复现，不是新增湿实验或临床验证。模型仅用于研究，未经临床或诊断用途验证或批准。

[原文](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease)
