# MUVE借助视频视觉对齐实现无监督词语翻译

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-03-11

MUVE使用主题相近但互不配对、分别由不同语言解说的视频，通过交替训练并共享视频表征，在共同的双语—视觉嵌入空间中对齐词语与 narration。该方法可补充不使用视觉的纯语言无配对语料翻译技术；博客报告其提升无监督词语翻译质量，尤其在英韩、英日等语言差异大、双语语料统计不同或训练数据有限时更明显。

### 用途

为缺少平行语料、但能获得同主题多语解说视频的场景提供视觉监督思路，可辅助改进无监督双语词嵌入和词语翻译。

### 证据与限制

博客未给出数值结果，结论针对词语翻译及所述数据条件，不能直接推广到一般句子翻译；方法依赖不同语言视频具有可比主题和视觉情境。

[原文](https://deepmind.google/blog/visual-grounding-in-video-for-unsupervised-word-translation)
