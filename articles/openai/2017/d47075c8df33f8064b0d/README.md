# Roboschool：开源机器人模拟环境

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-05-15

文章介绍当时发布的 Roboschool：基于 Bullet、集成 OpenAI Gym 的开源机器人模拟软件，首批提供12个环境，其中8个作为既有 MuJoCo 环境的免费替代并调整运动表现。新增人形机器人任务要求追随移动目标、转向及跌倒恢复，同时支持多人 Pong 等共同训练场景；文章也展示了对抗训练中策略反复振荡的失败案例。

### 用途

为研究交互式运动控制、抗扰动恢复和多智能体训练提供环境设计参考，也提示单纯前进任务可能掩盖策略脆弱性。

### 证据与限制

展示的是模拟策略，未证明能迁移到真实机器人；部分步态仍不自然，多智能体同步训练也可能无法有效收敛，许可与可用性描述均属于当时状态。

[原文](https://openai.com/index/roboschool)
