---
article_id: 13f7cf10cef7a7c240ca
source_content_hash: 025bc4418ed3feef2319e384c3d77cb0a47b028f5f2f76ad82b7c63b2b1dcc53
generated_at: '2026-11-13T15:44:08+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 025bc4418ed3feef2319
source_anchor: Rerun continued to improve beyond OpenAI Five’s skill, and reached
  over
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:08+00:00'
  source_content_hash: 025bc4418ed3feef2319e384c3d77cb0a47b028f5f2f76ad82b7c63b2b1dcc53
---

# OpenAI Five：大规模深度强化学习在 Dota 2 中的训练与评估

报告介绍 OpenAI Five 如何应对长时程、部分可观测和高维动作空间：五名英雄共享约1.59亿参数、以4096单元 LSTM 为核心的策略网络，通过 PPO、广义优势估计和人工塑形奖励训练，80%的对局与当前策略自博弈，20%对抗历史版本，分布式系统将游戏采样、推理和优化分离，支持百万时间步级批量更新。团队利用称为 surgery 的参数迁移工具，在模型结构、观测及游戏规则变化时延续训练，历经十个月后以2比0击败当时的世界冠军 OG，并在7257场公开对局中取得99.4%胜率，但该成绩限于受约束的游戏设置，且把人类弃赛计为获胜。使用最终环境从头训练的 Rerun，以约五分之一的优化计算量达到原系统水平，随后对原系统胜率超过98%；早期消融显示扩大批量带来次线性加速，数据陈旧和过度复用明显拖慢学习，而延长成熟策略的奖励折扣时域至6至12分钟可改善表现，但这些结果不证明同样规律适用于全部训练阶段或其他任务。

**阅读价值：**可用于设计长时程多智能体强化学习系统：参考采样与优化解耦、监测策略版本滞后和样本复用、维护历史对手池，以及通过保持策略行为的参数迁移支持持续迭代；Rerun 对照也便于区分探索阶段的开发成本与最终训练配置的计算需求。

**证据与限制：**评估仅支持17名英雄，并排除部分需要控制多个单位的物品或机制；输入是结构化游戏状态，购装、技能升级和信使控制等仍依赖脚本，与人类操作条件不同。公开比赛的7215场胜局中有3140场来自弃赛；多数消融限于较小规模的早期训练，未对每种配置重复多次或单独调优。报告的计算量仅统计优化部分，不能等同项目总成本；surgery 延续训练的最终水平仍低于从头训练，跨任务推广属于作者假设。

[原文](https://arxiv.org/pdf/1912.06680)
