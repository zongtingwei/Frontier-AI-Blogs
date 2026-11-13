---
article_id: 04d5ab9abf76c0e562c6
source_content_hash: 5d708537f1de435a442fe919745c35b127dfffcad09d7ab413488ce51497995e
generated_at: '2026-11-13T15:45:54+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 5d708537f1de435a442f
source_anchor: We show that asymmetric inputs for training outperforms symmetric inputs
  by significant margins.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:54+00:00'
  source_content_hash: 5d708537f1de435a442fe919745c35b127dfffcad09d7ab413488ce51497995e
---

# 非对称 Actor-Critic：利用仿真完整状态训练视觉机器人策略

报告提出非对称 Actor-Critic：训练时让评论家网络读取仿真中的完整状态、目标状态与动作，策略网络只读取当前图像和目标图像，部署时无需完整状态；实现以 DDPG 为基础，结合事后经验回放处理稀疏奖励，并通过预测完整状态的辅助瓶颈层改善训练效率。作者在 Particle、Reacher 和 Fetch Pick 三种仿真环境中比较对称输入、非对称输入及 DAgger 模仿学习，报告非对称方法最终表现更好，模仿学习虽初期学习较快却较早饱和，瓶颈层则改善学习速度或稳定性，曲线展示五个随机种子的变异。结合纹理、光照、相机和深度随机化后，仅用仿真训练的策略在真实 Fetch 机械臂抓取、前推和移动方块任务中分别取得五次测试全部成功，取消全部随机化后三项均失败；不过实机样本很小，且使用深度补洞和机器人局部覆色等处理，结果不能直接推广到任意物体或场景。

**阅读价值：**可作为视觉机器人学习的实验设计参考：将训练期可得的完整状态用于价值估计，结合稀疏奖励回放，并通过随机化消融检验仿真到实机迁移的关键条件。

**证据与限制：**实机每项任务仅测试五次；仿真 Fetch Pick 固定夹爪旋转，并让一半训练回合从已抓住方块的状态开始。实机评估采用特定机械臂、相机和方块，主要使用仿真目标图像，未证明复杂开放环境中的可靠性。

[原文](https://arxiv.org/pdf/1710.06542)
