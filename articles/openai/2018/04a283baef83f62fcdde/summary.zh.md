---
article_id: 04a283baef83f62fcdde
source_content_hash: 5784367e15fcfcc820c43fd99f10f9d1e16f51e7b3c7b912a0da43d4dec2b560
generated_at: '2026-12-19T06:33:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5784367e15fcfcc820c4
source_anchor: top performance was 4,692 after training while the theoretical max
  is 10,000
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:36+00:00'
  source_content_hash: 5784367e15fcfcc820c43fd99f10f9d1e16f51e7b3c7b912a0da43d4dec2b560
  reading_scope: full_text
---

# OpenAI Retro Contest 结果公布：PPO 与 Rainbow 改进方案领先

博客介绍首届 Retro Contest（探索从过往经验中泛化的强化学习算法）的结果：两个月内923支队伍注册、229支提交方案，自动评估系统共执行4,448次评估。最终评估改用11个设计师手工制作的 Sonic 关卡、每关3次运行；冠军 Dharmaraja 得分4692（理论满分10000），前三名均基于调整或扩展 PPO/Rainbow 等现有算法。博客当时表示这一结果验证了 Sonic 基准难以通过比赛特有技巧作弊，并计划数月后举办第二轮比赛。

**阅读价值：**可了解该迁移学习基准的评测设计与参赛方案细节：冠军用RGB图像、增强动作空间和基于感知哈希访问新状态的奖励；亚军mistake基于Rainbow基线改进n-step Q学习、增加CNN层并降低目标更新间隔；季军aborg使用额外训练关卡和针对快速学习调优的超参数，可用于研究强化学习快速适应问题的参考。

**证据与限制：**成绩与结论来自当时官方比赛报告，仅反映 Sonic 关卡上的强化学习快速适应任务表现；排行榜测试集为五个低质量自建关卡，存在过拟合风险，故最终采用独立测试集。博客提及的一些方案（如DeepMimic、YOLO）未奏效；文中计划的新一轮比赛仅为当时的计划陈述。

[原文](https://openai.com/index/retro-contest-results)
