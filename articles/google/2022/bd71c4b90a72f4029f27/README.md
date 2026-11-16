# MuZero用于YouTube视频压缩码率控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-02-11

DeepMind与YouTube把MuZero用于开源VP9编码器libvpx，由MuZero-RC替代默认码率控制机制，逐帧选择量化参数QP，在相近质量下降低码率。自我竞争机制将当前表现与历史表现比较，把复杂压缩目标转成WIN/LOSS信号，以适应视频内容和质量的变化；官方报告称，在部分YouTube直播流量上线后，大批多样视频平均码率降低4%。

### 用途

为强化学习处理编码器中的序列决策提供了实际案例，包括跨视频泛化、质量与码率约束，以及把多项目标转成可优化信号的方法。

### 证据与限制

结果来自官方介绍的预印本和部分线上流量，4%是特定视频集合上的平均值；当前只替代QP选择这一编码环节，并未证明能自动完成全部编码决策或推广到其他现实系统。

[原文](https://deepmind.google/blog/muzeros-first-step-from-research-into-the-real-world)
