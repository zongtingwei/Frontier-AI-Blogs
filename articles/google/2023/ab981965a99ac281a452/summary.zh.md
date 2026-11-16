---
article_id: ab981965a99ac281a452
source_content_hash: f607b5efa2775cf0d955c0d3b545005ebcece28bc762c5999616fade5373019c
generated_at: '2026-11-16T11:05:49+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f607b5efa2775cf0d955
source_anchor: categorised 89% of all 71 million possible missense variants as either
  likely pathogenic or likely benign
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:49+00:00'
  source_content_hash: f607b5efa2775cf0d955c0d3b545005ebcece28bc762c5999616fade5373019c
  reading_scope: full_text
---

# AlphaMissense对7100万错义突变致病性进行分类

博客介绍DeepMind发布的AI工具AlphaMissense，基于AlphaFold微调而成，对人类蛋白质全部7100万种可能的错义突变进行致病性评分，将89%分类为可能致病（32%）或可能良性（57%），而此前仅约0.1%经专家确认。模型代码和全部预测已开放，并与EMBL-EBI合作接入Ensembl VEP，与Genomics England的合作评估确认了预测的准确性。

**阅读价值：**研究者可用该免费目录（含19,000余个人类蛋白的2.16亿种单氨基酸替换预测及每基因平均分）预筛变异、优先安排湿实验资源，并借助基因平均分评估基因演化约束。

**证据与限制：**博客明确指出预测不设计为直接临床使用，应结合其他证据解读；分类阈值在已知致病数据库上精度约90%，模型不预测突变引起的结构变化或蛋白稳定性影响。

[原文](https://deepmind.google/blog/a-catalogue-of-genetic-mutations-to-help-pinpoint-the-cause-of-diseases)
