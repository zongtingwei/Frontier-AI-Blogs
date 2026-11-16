# GR-RL：用强化学习实现真机机器人系鞋带的灵巧操作框架

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-02

字节跳动 Seed 团队介绍 GR-RL 框架，用于长时程、高精度灵巧操作，并在真机上完成系鞋带任务。方法分三阶段：用 critic 模型对遥操作轨迹做反事实负样本标注并离线 RL 过滤低质量片段；利用双臂镜像对称做数据增广；在线阶段通过 51.5M 参数的噪声预测器在潜空间探索，配合双缓冲策略微调 flow 模型策略。官方报告数据过滤后成功率为 61.6%，镜像增广后达 72.7%，经约 150 轮真机在线 RL 提升至 83.3%，并观察到自动重试与调整场景的行为。

### 用途

了解 VLA 模型在形变物体、毫米级精度、长时程任务上的具体训练方案，包括负样本构造、镜像增广、潜空间探索和双缓冲在线 RL 的工程细节，可参考其技术报告与主页复现或迁移到类似操作任务。

### 证据与限制

成功率等数字来自博客介绍的企业自报真机实验，仅针对系鞋带这一特定任务与 ByteMini-v2 机器人平台；未给出跨任务泛化或其他环境的独立评测。

[原文](https://seed.bytedance.com/en/blog/gr-rl-a-breakthrough-in-dexterous-manipulation-achieving-the-first-real-robot-shoe-lacing-with-reinforcement-learning)
