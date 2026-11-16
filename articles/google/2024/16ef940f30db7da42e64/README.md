# AutoRT、SARA-RT 与 RT-Trajectory 推进机器人研究

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-01-04

AutoRT 用视觉语言模型理解场景、由大语言模型提议并选择任务，七个月内在办公楼协调最多20台、累计52台机器人，收集77,000次试验和6,650项任务，并配合任务禁令、关节限力及人工急停。SARA-RT 以 up-training 将注意力从二次复杂度转为线性，最佳模型比 RT-2 准确率高10.6%、速度快14%。RT-Trajectory 在训练视频叠加夹爪二维轨迹，在41个未见任务上成功率63%，RT-2 为29%。

### 用途

三项工作分别提供扩大真实机器人数据采集、降低 Transformer 控制开销和复用运动轨迹信息的实现路径，便于按数据、速度或泛化瓶颈选型。

### 证据与限制

数据来自特定办公楼和受监督安全条件，不能证明家庭自主使用安全；速度与成功率是所报模型和任务上的实验结果，三者整合仍属未来愿景。

[原文](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics)
