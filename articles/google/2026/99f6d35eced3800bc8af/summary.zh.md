---
article_id: 99f6d35eced3800bc8af
source_content_hash: ffd0b99197d4afb476c52ef470b18121b099db6a1c312330f9579f68d5208cc2
generated_at: '2026-11-16T12:54:00+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ffd0b99197d4afb476c5
source_anchor: 'two distinct, purpose-built architectures for training and inference:
  TPU 8t and TPU 8i'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:59+00:00'
  source_content_hash: ffd0b99197d4afb476c52ef470b18121b099db6a1c312330f9579f68d5208cc2
  reading_scope: full_text
---

# 谷歌第八代TPU：面向智能体时代的双芯片架构

博客介绍谷歌在Cloud Next发布的第八代TPU，含训练与推理两种专用架构，计划年内正式可用。TPU 8t面向大规模训练：超级pod扩展至9,600芯片、2 PB共享HBM，每pod算力121 ExaFlops，较上一代近3倍提升，配合Virgo网络与Pathways支持百万芯片级近线性扩展，目标“好put”超过97%。TPU 8i面向低延迟推理：288 GB HBM加384 MB片上SRAM，ICI带宽翻倍至19.2 Tb/s，片上延迟最高降低5倍，性价比较上一代提升80%。两款芯片均采用Axion ARM CPU主机，每瓦性能较Ironwood提升最高2倍。

**阅读价值：**了解训练与推理专用TPU的差异化设计思路与关键规格，可用于评估大规模模型训练与智能体推理的硬件选型。

**证据与限制：**所有性能与效率数字为谷歌官方报告，产品发布时称“年内晚些时候正式可用”，博客未提供第三方测试数据。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era)
