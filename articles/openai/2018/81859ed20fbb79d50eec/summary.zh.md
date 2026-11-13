---
article_id: 81859ed20fbb79d50eec
source_content_hash: b6cac80b9ce419b1aa959cfa2c32985861dbb576f4d76065f8b9a814187d1045
generated_at: '2026-11-13T15:45:54+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: b6cac80b9ce419b1aa95
source_anchor: 'The idea behind Hindsight Experience Replay (HER) is very simple:'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:54+00:00'
  source_content_hash: b6cac80b9ce419b1aa959cfa2c32985861dbb576f4d76065f8b9a814187d1045
---

# 事后经验回放：通过重标目标学习稀疏奖励任务

报告提出事后经验回放 HER：保留原始目标经验，同时把轨迹中实际达到的状态对应目标作为替代目标，重新计算奖励并用于离策略学习，使未完成原目标的经历也能提供训练信号；方法结合目标条件策略与价值函数，要求能够从状态得到已满足的目标，且目标改变不影响环境动力学。位翻转实验中，普通 DQN 只能解决不超过13位的任务，加入 HER 后可解决至50位；在推物、滑动物体和抓取放置三项机械臂仿真任务中，DDPG 加入 HER 后表现显著改善，从同一回合后续状态抽取4或8个替代目标的策略最佳，但这只支持所测设置，不能推导所有奖励塑形方法均无效。实体抓取放置策略最初仅成功2/5次，在仿真重训时向策略观测加入标准差1厘米的噪声后达到5/5次；报告同时披露抓取训练半数回合从已抓住物体的示范状态开始，推物任务另加穿透惩罚，实体部署则由视觉估计初始化仿真并发送仿真关节目标，须据此理解“稀疏奖励”和迁移结果的范围。

**阅读价值：**可用于理解如何复用失败轨迹训练多目标策略，并参考 final、future、episode 和 random 目标采样比较，评估重标经验比例与原始经验保留比例对学习的影响。

**证据与限制：**HER 依赖可重标目标及可重算奖励的任务结构，报告主要验证 DQN、DDPG 和特定机器人任务；实体结果每种设置仅5次，且只验证抓取放置。仿真训练包含示范初始状态和接触穿透惩罚，不能概括为所有任务都无需额外训练设计或完全依靠纯二元奖励。

[原文](https://arxiv.org/pdf/1707.01495)
