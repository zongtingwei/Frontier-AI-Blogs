# GR-RL：以真机强化学习实现连续穿鞋带

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-02

博客介绍字节跳动 Seed 团队的 GR-RL，用 Critic Transformer 评估动作，经离线强化学习筛选演示数据、双臂镜像增强和在线 steering RL，解决模仿学习中的次优片段与训练推理执行错位。在 ByteMini-v2 穿鞋带实验中，成功率由 GR-3 的45.7%依次升至61.6%、72.7%和83.3%，在线阶段约用150次真机闭环探索，并出现滑落后重试等恢复行为。

### 用途

为长时程、毫米级柔性物体操作提供离线数据净化、隐空间探索和在线微调的具体组合，也给出分阶段消融结果，可用于设计真机强化学习流程。

### 证据与限制

结果来自团队官方报告，仅在 ByteMini-v2 的指定穿鞋孔、稀疏奖励任务中验证，不能直接推广到其他机器人或通用操作。稀疏含噪奖励下仍会出现行为偏移，可能与噪声预测器容量及隐空间信用分配有关。

[原文](https://seed.bytedance.com/en/blog/gr-rl-a-breakthrough-in-dexterous-manipulation-achieving-the-first-real-robot-shoe-lacing-with-reinforcement-learning)
