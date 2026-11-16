---
article_id: dbaab29cf1c9375f2f18
source_content_hash: 2a693e6b916b7063808c2af060d0b57e93dc766fdacebe9f4e5e290eb92fdce8
generated_at: '2026-11-16T11:05:40+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2a693e6b916b7063808c
source_anchor: SCAN learns both the visual primitives and conceptual abstractions
  primarily from unsupervised observations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  source_content_hash: 2a693e6b916b7063808c2af060d0b57e93dc766fdacebe9f4e5e290eb92fdce8
  reading_scope: full_text
---

# SCAN网络：通过重组已有概念创造新视觉概念

博客介绍DeepMind论文提出的Symbol-Concept Association Network（SCAN），一个能学习有根基的视觉概念层级的神经网络组件。SCAN先在DeepMind Lab模拟3D世界中从观察学习可解释的视觉基元（颜色、形状、位置等），再通过少量图像-语言标签对学习概念及其重组算子（如“and”“ignore”），之后可仅凭语言指令想象从未见过的新概念，如蓝色苹果。官方称每个概念仅需约五个图像-标签对即可学习。

**阅读价值：**展示了以极少监督样本学习可组合视觉概念的具体方法，对研究组合性、少样本概念学习与视觉-语言关联的工作有参考价值。

**证据与限制：**训练与演示均在DeepMind Lab的受限模拟环境（帽子、行李箱、冰棒等少数物体）中进行，概念范围有限；结果为当时的研究演示，不意味着可推广至开放世界的真实视觉概念。

[原文](https://deepmind.google/blog/imagine-this-creating-new-visual-concepts-by-recombining-familiar-ones)
