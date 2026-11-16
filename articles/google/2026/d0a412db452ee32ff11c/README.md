# D4RT：四维动态场景重建与追踪的统一模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-22

Google DeepMind介绍D4RT（Dynamic 4D Reconstruction and Tracking），用统一的编码器-解码器Transformer处理视频，通过查询机制回答“某个像素在任意时间、从指定相机视角位于3D空间何处”，从而以单一框架完成点追踪、点云重建和相机位姿估计。官方技术报告称其比此前方法快18至300倍，在单个TPU上约5秒处理一分钟视频（此前最优方法需约10分钟）。

### 用途

了解用查询式统一架构替代多个专用模型做4D重建的思路，以及其在机器人、AR和世界模型等下游方向的潜在应用。

### 证据与限制

效率与性能数据来自官方报告（arXiv:2512.08924）的自报评测；机器人与AR应用属于博客展望，未给出实际部署验证。

[原文](https://deepmind.google/blog/d4rt-teaching-ai-to-see-the-world-in-four-dimensions)
