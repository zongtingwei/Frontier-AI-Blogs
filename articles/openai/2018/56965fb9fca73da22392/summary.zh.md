---
article_id: 56965fb9fca73da22392
source_content_hash: 919ea24cd3338e47d40792303a271a5b0b6dc7f1a141333d561602905e5dc5b3
generated_at: '2026-11-13T14:57:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 919ea24cd3338e47d407
source_anchor: "a new reinforcement learning (RL) benchmark based on\n           \
  \                                    the Sonic the HedgehogTM video game franchise"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:27+00:00'
  source_content_hash: 919ea24cd3338e47d40792303a271a5b0b6dc7f1a141333d561602905e5dc5b3
---

# Gotta Learn Fast：基于Sonic游戏的强化学习泛化基准技术报告

这份技术报告（System/Model Card 性质的基准报告）介绍了一个基于刺猬索尼克（Sonic the Hedgehog）系列游戏的强化学习基准，用于衡量迁移学习和少样本（few-shot）RL算法的跨任务泛化能力。基准基于 Gym Retro 项目构建，使用 Sonic 1、Sonic 2 和 Sonic 3 & Knuckles 三款游戏，共 58 个存档关卡（ROM、zone、act 组合），其中测试集为 11 个关卡：从多 act 的 zone 中随机选取 act，使测试关卡主要包含训练集中的纹理和物体但布局不同。环境要求使用 frame skip 为 4，并加入概率 0.25 的随机延迟（sticky frame skip）防止脚本化解法；奖励由水平位移（归一化到通关得 9000）和完成奖励（1000 线性衰减至 0）组成；每个测试关卡评测 100 万时间步。报告给出了基线结果：Rainbow 得分 2748.6、JERK（无深度学习的脚本方法）1904.0、PPO 1488.8、Joint PPO（先在全部训练关卡联合训练再微调）3127.9、Joint Rainbow 2969.2，人类玩家 7438.2。Joint PPO 比普通 PPO 高约 100%，说明训练关卡信息确实发生了迁移，但迁移收益与从零训练最好结果差距不大，且远未接近 9000–10000 的满分。

**阅读价值：**为研究 RL 迁移学习和少样本学习提供了带训练/测试关卡划分的标准化基准，含评测流程（每测试关卡 100 万时间步、各关卡独立评测）、奖励设计细节和六组基线分数，可直接用于复现对比或设计新算法；基线分数表（附录 C、D）给出逐关卡成绩，便于定位哪些关卡泛化困难。

**证据与限制：**结果来自 2018 年报告中的三个 Sonic 游戏和当时特定超参设置，基线均只运行三次随机种子，误差范围较大；报告自述满分（9000–10000）远未达到，且承认存在 Sonic 专属技巧可能优于通用元学习方法、1M 时间步内不迁移也可能通关、关卡掌握含记忆成分等潜在问题；基线结论仅适用于该基准，不能推广到其他 RL 任务。

[原文](https://arxiv.org/pdf/1804.03720)
