---
article_id: 29e5c54564200d5a1b93
source_content_hash: 1087e26abfc7482cc2ee63903466dfbe1a7b7fae9f31346d7be8118ce9a18d42
generated_at: '2026-11-16T11:12:35+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 1087e26abfc7482cc2ee
source_anchor: Finally, we used this new dataset to fine tune
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:35+00:00'
  source_content_hash: 1087e26abfc7482cc2ee63903466dfbe1a7b7fae9f31346d7be8118ce9a18d42
  reading_scope: full_text
---

# AligNet 让视觉模型表征更接近人类概念结构

研究先用冻结的 SigLIP-SO400M 和经正则化的小适配器，在 THINGS 人类“三选一异类”判断上训练教师模型，再由教师在百万张图片上生成 AligNet 数据，充分微调学生模型，避免直接用小数据微调导致过拟合和遗忘。官方报告，对齐模型在多排列、新 Levels 数据集等任务上更符合人类判断，并在少样本学习和分布偏移任务上表现更好，其决策不确定性还与人类作答时长相关。

**阅读价值：**提供用合成人类式判断扩展认知科学小样本、重组视觉表征的方法，可用于研究概念层级、模型泛化和人机判断差异。

**证据与限制：**结论来自所述模型、数据集和任务，不能推广为所有视觉系统都更接近人类或在现实场景中必然可靠；教师生成数据可能承继其偏差，博客也未在正文中给出各项提升幅度。

[原文](https://deepmind.google/blog/teaching-ai-to-see-the-world-more-like-we-do)
