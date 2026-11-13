---
article_id: 3457d97372618d887c8a
source_content_hash: 892f8ba18c373e8f8f5111e9d92d1c69c0d008056fa2889b32a69abdc93108ae
generated_at: '2026-11-13T15:46:12+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 892f8ba18c373e8f8f51
source_anchor: We see that policies trained with A3C, TRPO, and DQN are all susceptible
  to adversarial inputs.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:12+00:00'
  source_content_hash: 892f8ba18c373e8f8f5111e9d92d1c69c0d008056fa2889b32a69abdc93108ae
---

# 神经网络强化学习策略的对抗扰动与跨模型迁移评测

报告研究已经训练完成的强化学习策略在推理阶段受到输入扰动时的脆弱性，在四款 Atari 游戏上比较 DQN、TRPO 和 A3C，并以三种范数约束下的 FGSM 作为评测方法，分别考察可访问目标网络的白盒情形与依靠独立策略迁移的黑盒情形。每个游戏和算法组合从五次随机初始化训练中筛选表现较好的策略，最多保留三个，每项回报结果按十条轨迹的未折扣累计奖励取平均；实验发现三类算法均会因较小扰动明显退化，许多白盒设置下平均回报下降至少50%，DQN 在若干游戏中比另两种算法更脆弱。扰动还能跨随机初始化、训练轨迹及训练算法迁移，通常目标信息越少效果越弱，但多数游戏中的跨算法迁移仍造成显著性能下降；报告据此提出将对抗训练和推理时输入检测作为后续防御方向，实际证据仍限于游戏模拟器，未验证物理环境攻击或这些防御措施的有效性。

**阅读价值：**为强化学习系统的稳健性评估提供参考框架：同时比较累计回报、不同训练算法和跨模型迁移，检查高正常任务分数是否掩盖输入敏感性，并明确评测者对环境和目标模型掌握的信息。

**证据与限制：**黑盒评测仍假设能够访问训练环境，并非完全未知环境；实验采用特定前馈网络、四款游戏及筛选后的少量策略，不能推导所有强化学习算法的安全排序。真实机器人或自动驾驶风险属于讨论中的外推，防御方法仅为研究建议。

[原文](https://arxiv.org/pdf/1702.02284)
