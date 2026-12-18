# GR-3 通用机器人模型及 ByteMini 实验结果

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-22

ByteDance Seed 发布 4B 视觉—语言—动作模型 GR-3，采用 MoT 与基于 flow-matching 的 DiT，结合机器人遥操作、VR 人类轨迹和公开视觉—语言数据训练，并配套 22 自由度 ByteMini。官方在 99 个物体、861 次抓取放置实验中报告基础成功率 96.3%，未见物体成功率比 π0 高 17.8%；每物体仅 10 条 VR 轨迹可将成功率由不足 60% 提至超过 80%。餐桌清理平均进度超过 95%，挂衣为 86.7%。

### 用途

其架构、三类数据协同训练和少量人类轨迹微调结果，可为通用机器人操作、长程任务与双臂柔性物体研究提供实验参考。

### 证据与限制

结果来自官方特定任务和对照实验，不能据此推断普遍家庭场景表现。官方承认模型仍会误解含新概念或物体的未见指令、难抓未见形状，并可能在分布外意外中卡住；扩大数据与参数、引入强化训练均为后续计划。

[原文](https://seed.bytedance.com/en/blog/gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
