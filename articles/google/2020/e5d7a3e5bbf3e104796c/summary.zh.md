---
article_id: e5d7a3e5bbf3e104796c
source_content_hash: d55ff270aafed854f481471be28818cffd7acb58153ac3b5d951c871f163f92f
generated_at: '2026-11-16T11:12:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d55ff270aafed854f481
source_anchor: The model is trained by alternating between videos narrated in one
  language
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:38+00:00'
  source_content_hash: d55ff270aafed854f481471be28818cffd7acb58153ac3b5d951c871f163f92f
  reading_scope: full_text
---

# MUVE借助视频视觉对齐实现无监督词语翻译

MUVE使用主题相近但互不配对、分别由不同语言解说的视频，通过交替训练并共享视频表征，在共同的双语—视觉嵌入空间中对齐词语与 narration。该方法可补充不使用视觉的纯语言无配对语料翻译技术；博客报告其提升无监督词语翻译质量，尤其在英韩、英日等语言差异大、双语语料统计不同或训练数据有限时更明显。

**阅读价值：**为缺少平行语料、但能获得同主题多语解说视频的场景提供视觉监督思路，可辅助改进无监督双语词嵌入和词语翻译。

**证据与限制：**博客未给出数值结果，结论针对词语翻译及所述数据条件，不能直接推广到一般句子翻译；方法依赖不同语言视频具有可比主题和视觉情境。

[原文](https://deepmind.google/blog/visual-grounding-in-video-for-unsupervised-word-translation)
