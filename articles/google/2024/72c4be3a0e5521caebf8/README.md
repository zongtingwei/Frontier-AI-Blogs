# AlphaChip以强化学习加速芯片布局

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-26

AlphaChip把芯片布局视为游戏，逐个放置元件并按最终布局质量获得奖励，利用边式图神经网络学习元件关系并跨芯片泛化；官方称其数小时可生成超越人类或相当的布局，而非数周或数月。该方法用于2020年以来三代Google TPU，也用于Axion处理器，MediaTek当时扩展该方法以改善先进芯片的功耗、性能和面积；博客同时发布Nature增刊、预训练检查点及AlphaChip名称。

### 用途

可了解预训练、图表示与在线搜索在芯片布局中的组合，以及从开源方法到TPU和外部芯片设计的应用链条。

### 证据与限制

性能和应用影响主要来自Google及合作方报告，未在博客中给出统一第三方对照数据；MediaTek等引述属于合作方评价，覆盖逻辑综合、制造等更多阶段仍是未来设想。

[原文](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design)
