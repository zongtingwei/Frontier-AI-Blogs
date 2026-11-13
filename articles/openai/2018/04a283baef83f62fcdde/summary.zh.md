---
article_id: 04a283baef83f62fcdde
source_content_hash: 4ea88c94b18ee1334e1c38b703fe3b339e7c3328e1ff2e3f4c53cf9de412d87e
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: Therefore, we used a completely different test set for the final evaluation.
validation: schema, Chinese text, exact source anchor, source version
---

# Retro 竞赛结果：迁移学习与基线调优的表现

文章公布首届 Retro 竞赛结果：923 支队伍注册，229 支提交方案，领先方法主要来自对 PPO 和 Rainbow 的调优或扩展。为降低公开榜单过拟合，最终评测改用 11 个独立定制关卡，每关运行三个随机种子；冠军 Dharmaraja 获得 4692 分，理论满分为 10000。前三名分别采用预训练后微调或从头训练，凸显迁移学习与超参数选择的重要性。

**阅读价值：**可用于参考强化学习竞赛的隐藏测试集设计，并比较探索奖励、动作空间、网络结构和微调学习率等实际改进方向。

**证据与限制：**结果限于该 Sonic 基准及其计算预算；决赛仅评估公开榜单前十名的最新提交。获奖方案的多项改动并不能分别被视为已通过消融验证的独立增益。

[原文](https://openai.com/index/retro-contest-results)
