---
article_id: bb4559fb85eefb33bf8c
source_content_hash: 06ddf4a3d3c33b101c549d025dd3b9cd36e80b36abd509f8dc43a8dbd52be66d
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: There are no explicit incentives for agents to interact with objects
  in the environment;
validation: schema, Chinese text, exact source anchor, source version
---

# 多智能体互动中涌现的工具使用

文章报告，在模拟捉迷藏环境中，智能体仅围绕隐藏与发现的团队目标训练，便逐步形成最多六种策略及反制策略，包括利用物体构筑掩体。研究使用自博弈与 PPO，发现大规模训练对推进策略阶段很重要，并将竞争产生的自动课程与计数式探索进行比较。尽管捉迷藏预训练在多项迁移任务上较好，却未显著改善总体表现或收敛时间。

**阅读价值：**为研究多智能体竞争如何产生技能提供实验思路，也说明应通过迁移任务检验技能复用，不能只凭原环境中的复杂行为判断进步。

**证据与限制：**结果来自特定物理模拟器，智能体可能利用环境或引擎漏洞；迁移收益有限，更复杂环境中能否产生通用技能仍是研究假设。

[原文](https://openai.com/index/emergent-tool-use)
