# ByteDance Seed 发布 GR-3 通用机器人模型与 ByteMini 双臂移动机器人

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-22

ByteDance Seed 官方博客介绍 GR-3，一个 4B 参数的视觉-语言-动作（VLA）模型，采用 mixture-of-transformers 架构与基于 flow-matching 的扩散 transformer 动作模块。其训练结合遥操作机器人轨迹、VR 设备采集的人类轨迹（约每小时 450 条，高于遥操作的 250 条）与公开视觉-语言数据共同训练，仅需少量人类轨迹即可微调适配新任务。配套的 ByteMini 机器人有 22 自由度和球面腕关节设计。官方实验显示，在 99 个物体、861 次抓放实验中 GR-3 基本场景指令遵循率 98.1%、成功率 96.3%，对未见物体成功率比基线 π0 高 17.8%；餐桌收拾任务平均进度超过 95%，挂衣任务平均进度 86.7%，每物体仅 10 条人类轨迹可将未见物体成功率从低于 60% 提升到高于 80%。

### 用途

了解 VLA 模型结合网络级视觉-语言数据、VR 人类轨迹与机器人轨迹的混合训练方案及其实验结果，可用于机器人操作模型的数据策略与评测设计参考；文中的消融对比（有无共同训练、π0 基线）提供了量化证据。

### 证据与限制

内容为 ByteDance Seed 自报的官方测试结果，实验在其实验室设定场景中进行，性能数字未经第三方独立验证；官方也承认模型在涉及新概念的未见指令和新形状物体抓取上仍会出错，引入强化学习属于未来计划而非已完成工作。

[原文](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
