# WaveNet直接建模原始音频波形

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-09-08

博客介绍WaveNet：以自回归方式逐个采样点生成原始波形，并用膨胀卷积使感受野随深度指数增长；输入文本特征可控制语音内容，说话人身份可控制声音。基于Google TTS数据的盲测MOS评分来自100个测试句、500多次评分，官方报告其在美国英语和普通话上均将当时最佳系统与人声的差距缩小逾50%，还展示了多说话人语音和无乐谱条件的古典钢琴生成。

### 用途

适合理解原始波形生成、条件语音合成和膨胀卷积的设计，并为TTS主观评测及多说话人建模提供参考。

### 证据与限制

结果限于当时数据集、语言和主观听测；逐点采样计算开销大。无文本条件时会产生含虚构词语的嘟囔，音乐样本也不代表可控作曲能力。

[原文](https://deepmind.google/blog/wavenet-a-generative-model-for-raw-audio)
