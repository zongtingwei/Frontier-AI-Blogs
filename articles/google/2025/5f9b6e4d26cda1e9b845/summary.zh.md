---
article_id: 5f9b6e4d26cda1e9b845
source_content_hash: 183d551e96ee5b57117d972dfd69aa4f679ace952d80370436fca572836783a9
generated_at: '2026-11-16T11:07:22+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 183d551e96ee5b57117d
source_anchor: comprising over 176,000 Latin inscriptions from across the ancient
  Roman world
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:22+00:00'
  source_content_hash: 183d551e96ee5b57117d972dfd69aa4f679ace952d80370436fca572836783a9
  reading_scope: full_text
---

# Aeneas：首个用于古罗马铭文语境化研究的 AI 模型

博客介绍与诺丁汉大学等合作开发并发表于 Nature 的 Aeneas，首个用于拉丁铭文语境化的多模态生成式模型。模型基于由 EDR、EDH、EDCS-ELT 整理的约17.6万条拉丁铭文数据集（LED），以铭文文本和图像为输入，检索相似铭文（parallels）、补全未知长度的缺失文字、判断行文年代与62个罗马行省的归属。补全任务在最长10字符缺口下 Top-20 准确率为73%，长度未知时降至58%；地理归属准确率72%，断代误差在 historian 给定区间13年以内。

**阅读价值：**研究者可通过 predictingthepast.com 交互使用 Aeneas，或用开源代码与 LED 数据集开展铭文研究；23位历史学家的协作评估显示，结合模型给出的平行文本与预测能提升复原、断代和归属表现。

**证据与限制：**模型针对拉丁铭文训练，其他古代语言需另行适配；对《Res Gestae Divi Augusti》的断代是概率分布而非定论，仅以量化方式呈现已有学术假说。

[原文](https://deepmind.google/blog/aeneas-transforms-how-historians-connect-the-past)
