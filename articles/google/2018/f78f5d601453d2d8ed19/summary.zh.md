---
article_id: f78f5d601453d2d8ed19
source_content_hash: 99b0f30bf2a3a2fa3e7c7eb016053bd039961a5e8b49ac4b12384b69595c08d6
generated_at: '2026-11-16T12:53:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 99b0f30bf2a3a2fa3e7c
source_anchor: the cost of running Broad's GATK Best Practices pipeline has been reduced
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:45+00:00'
  source_content_hash: 99b0f30bf2a3a2fa3e7c7eb016053bd039961a5e8b49ac4b12384b69595c08d6
  reading_scope: full_text
---

# Google Cloud 助力 Broad Institute 大幅降低基因组分析成本

博客介绍 Broad Institute 在 GCP 上将 GATK Best Practices 流水线的单基因组运行成本从2015年的45美元降至5美元出头，降幅约90%。具体优化包括：按任务需求匹配机型（节省约30%）、默认使用价格低80% 的 Preemptible VM（再省35%）、按负载选配 Persistent Disk（再省15%），以及 Verily 贡献的 HTSJDK 代码支持直接从 Cloud Storage 流式读取数据。Broad 平均每10分钟测序一个人类基因组，已处理超过76,000个基因组，每日产生24TB数据，并在 GCP 上存储超过36PB数据。开源的 GATK 4.0 流水线可经 FireCloud 免费访问，前1000名申请者每人获250美元计算与存储抵扣。

**阅读价值：**详细列出基因组流水线上云的降本手段及各自贡献的比例，可为生物信息学管线云迁移与成本优化提供具体参考。

**证据与限制：**成本与数据量数字为 Google 与 Broad 自报；250美元抵扣为当时的限量活动，不具长期效力。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/our-genes-how-google-cloud-helps-broad-institute-slash-cost-research)
