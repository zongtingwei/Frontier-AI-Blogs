---
article_id: f4604fca16d344eb5fcd
source_content_hash: 676a2d71709a00e16a7e4f5b9963695dd0d402e09d1b02818498c3c3ae9784ed
generated_at: '2026-11-16T11:06:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 676a2d71709a00e16a7e
source_anchor: SVO-Probes includes 48,000 image-sentence pairs and tests understanding
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  source_content_hash: 676a2d71709a00e16a7e4f5b9963695dd0d402e09d1b02818498c3c3ae9784ed
  reading_scope: full_text
---

# SVO-Probes：探测图像-语言 Transformer 的动词理解能力

DeepMind 博客介绍 SVO-Probes 数据集，包含 48,000 个图像-句子对、覆盖 400 多个动词，每个句子拆分为〈主语,动词,宾语〉三元组并配以仅在主语、动词或宾语上不同的负例图像，用于隔离模型在句子各成分上的弱点。测试显示标准多模态 Transformer 模型总体准确率仅 64.3%（随机水平 50%），其中动词仅 60.8%，明显低于主语（67.0%）和宾语（73.4%）。

**阅读价值：**为评估多模态模型的细粒度动词理解提供现成基准，可用于诊断模型在主语/动词/宾语匹配上的具体短板；数据集和模型代码在 GitHub 上发布，方便复现和对比。

**证据与限制：**结论限于该探测任务设置；负例仅改动三元组一个成分，与常规检索任务负例分布不同；实验针对当时的多模态 Transformer，未覆盖其他架构类别。

[原文](https://deepmind.google/blog/probing-image-language-transformers-for-verb-understanding)
