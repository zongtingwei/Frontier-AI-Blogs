# Gemini Robotics ER 2提升机器人时序推理与协作

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-30

博客介绍 Gemini Robotics ER 2，将其定位为机器人的高层具身推理模型，可与人对话、理解物理环境、规划多步任务，并把执行交给底层 VLA 模型或导航接口。它支持连续视频进度分类、关键时刻定位、工具调用和多机器人协作；官方报告称其在进度分类任务中准确率为57.4%，在关键时刻定位中准确率为91.3%、平均绝对距离为0.96秒，并在多种工具编排和安全基准上优于 ER 1.6。

### 用途

可用于研究视频驱动的任务进度跟踪、机器人工具编排、低延迟实时控制、多机器人协作及安全约束执行。

### 证据与限制

所列数字来自博客描述的官方评测，未在文中完整说明数据集、样本量、基线配置或统计不确定性；性能与安全结论不等同于真实部署中的可靠性或临床、工业结果。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-2)
