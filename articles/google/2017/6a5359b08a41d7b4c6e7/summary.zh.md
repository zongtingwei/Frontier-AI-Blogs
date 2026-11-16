---
article_id: 6a5359b08a41d7b4c6e7
source_content_hash: f69e9e035f6ec1150eed202adf6bf90c27b7f3fcfc7b1a452a11a91b3f1cdb1d
generated_at: '2026-11-16T15:45:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f69e9e035f6ec1150eed
source_anchor: 'we propose to share a “distilled” policy that captures common behaviour

  across tasks'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:17+00:00'
  source_content_hash: f69e9e035f6ec1150eed202adf6bf90c27b7f3fcfc7b1a452a11a91b3f1cdb1d
  reading_scope: full_text
---

# Distral：基于蒸馏策略共享的多任务强化学习技术报告

该报告提出Distral（Distill & transfer learning）多任务强化学习框架：不直接共享网络参数，而是让各任务策略向一个共享的“蒸馏”策略π0做KL正则，同时蒸馏策略通过蒸馏更新成为各任务策略的质心，整个学习过程由一个联合目标函数导出。目标函数包含期望回报、KL正则和熵正则（系数α、β），其中熵正则防止任务策略过早收敛为贪婪策略，从而在部分任务奖励稀疏时保持探索。作者在表格情形用soft Q-learning与策略蒸馏交替优化，在深度情形用联合随机梯度策略梯度更新，并提出两列（two-column）参数化加速迁移。实验先在双房间网格世界验证蒸馏策略能学到穿越走廊的稳健行为；随后在DeepMind Lab三组3D任务（8个Maze、4个Navigation、8个Laser-tag）上与三种A3C基线对比，使用每任务32个worker、异步RMSProp，9组超参数各4次运行。结果显示KL_2col和KL+ent_2col在Maze和Navigation上学习更快、最终性能更高、超参数鲁棒性更好；Laser-tag上单列Distral表现更好，整体未显著超过独立A3C，但明显优于多任务A3C。

**阅读价值：**可用于理解如何通过在策略空间而非参数空间正则来实现稳定的多任务/迁移强化学习；报告给出目标函数推导、熵正则对探索与迁移权衡的分析、七种算法变体的实现细节和超参数设置，可指导多任务RL算法设计或复现实验。

**证据与限制：**结果基于2017年的A3C基线和DeepMind Lab环境，任务规模有限（每实验4至8个任务）；Laser-tag任务上未超越单任务A3C；超参数按曲线下面积选取，报告本身指出熵项的退火或自适应调整等方向未实现；结论不保证推广到其他环境或后续算法。

[原文](https://arxiv.org/pdf/1707.04175)
