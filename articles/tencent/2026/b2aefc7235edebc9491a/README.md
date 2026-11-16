# Hy4 flash：面向日常办公任务的低成本多模态模型

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

博客介绍 Hy4 flash：总参数2240亿，每个 token 激活120亿参数，支持原生多模态和百万 token 上下文。模型结合混合注意力、LatentMoE、Engram、自蒸馏与强化学习，官方报告平均输出 token 减少50%，解码速度超过150 tokens/s。内部 WorkIndex 评测中，单任务平均成本为 Hy4 的1/20；85名内部用户参与的259项任务盲测中，其满意度接近 Claude Haiku 5.5，完成时间在参评模型中最短。

### 用途

可为文档处理、幻灯片制作、检索和电脑操作等任务的模型选型提供参考，尤其适合比较交付质量、完成时间与单任务成本；博客仍建议复杂长程软件工程任务使用 Hy4。

### 证据与限制

性能与效率数字来自官方及内部业务评测，不能直接推广至其他任务或部署环境；WorkIndex 成本与各业务场景指标的评测口径不同。价格、优惠和平台接入均为发布时表述，开放权重在文中仅属计划。

[原文](https://hunyuan.tencent.com/hy4-flash)
