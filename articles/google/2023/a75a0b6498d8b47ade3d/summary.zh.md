---
article_id: a75a0b6498d8b47ade3d
source_content_hash: 5e7b24dcc1ab7dfdb13532699d4d49298e6874d0f7a1f09881b654b7b95c68ab
generated_at: '2026-11-16T11:11:55+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5e7b24dcc1ab7dfdb135
source_anchor: Built by Google DeepMind, the Lyria model excels at generating high-quality
  music
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:55+00:00'
  source_content_hash: 5e7b24dcc1ab7dfdb13532699d4d49298e6874d0f7a1f09881b654b7b95c68ab
  reading_scope: full_text
---

# Lyria 音乐生成模型与两项创作实验

博客介绍 Google DeepMind 当时的 Lyria 模型，可生成含器乐和人声的音乐、执行转换与续写，并控制风格和演奏。YouTube Shorts 的 Dream Track 让少量创作者按主题和合作艺人生成30秒配乐，同时产出歌词、伴奏及仿艺人风格的 AI 人声；另一组工具探索旋律、乐器和人声之间的转换。Lyria 发布内容将嵌入人耳不可闻的 SynthID 音频水印。

**阅读价值：**可用于了解当时音乐生成系统的任务范围、短视频配乐流程，以及面向创作行业的音频水印设计。

**证据与限制：**Dream Track 仅面向有限创作者和参与艺人，工具仍在测试；水印抗噪、压缩和变速是设计目标，博客未给出独立检测准确率或普遍可用性证明。

[原文](https://deepmind.google/blog/transforming-the-future-of-music-creation)
