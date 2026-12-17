# HumanoidKick 助力清华获得 RoboCup 成人组冠军

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-01

2025 年 RoboCup 人形机器人 AdultSize 比赛在巴西萨尔瓦多结束，清华 Hephaestus 队以半决赛 12:0、决赛 5:2 夺冠，官方称这是中国机器人足球队首次获得该组别冠军。字节跳动 Seed 与清华赵明国团队共同开发并验证 HumanoidKick，以视觉端到端深度强化学习统一找球、追球和踢球，并通过精确建模、域随机化及数千环境并行训练实现仿真到真实比赛迁移。

### 用途

该案例展示了将视觉感知直接连接运动控制、把分散动作整合为比赛策略的方法，可作为人形机器人实时决策和仿真迁移研究的参考。比赛还体现了去中心化计算、实时动态响应与软硬件协同优化的工程组合。

### 证据与限制

证据来自一次特定足球赛事及合作双方的总结，比分和冠军证明的是该赛制下表现，不能据此推断通用机器人或其他动态任务的能力。文章未提供独立基线、消融实验或响应速度数值，将从竞赛经验推进到实际通用应用仍属展望。

[原文](https://seed.bytedance.com/en/blog/bytedance-seed-helps-tsinghua-win-robocup-championship)
