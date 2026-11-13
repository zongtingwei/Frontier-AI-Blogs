---
article_id: 29d9036eedf2ce0e8bad
source_content_hash: bb85fedc3dc47fee7048dd910e991ff52dca82236951f7c97760005b58425da3
generated_at: '2026-11-13T15:47:55+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: bb85fedc3dc47fee7048
source_anchor: The objective under this formulation is to maximize the expected total
  discounted reward
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:55+00:00'
  source_content_hash: bb85fedc3dc47fee7048dd910e991ff52dca82236951f7c97760005b58425da3
---

# RL²：通过慢速强化学习训练快速适应算法

报告提出RL²，将快速强化学习算法编码为循环神经网络：外层用TRPO缓慢更新GRU权重，内层接收观察、动作、奖励和终止标志，通过隐藏状态积累经验；同一任务的多个回合之间保留记忆，切换任务时重置，并优化整次试验的累计折扣奖励。评测覆盖随机多臂老虎机、10状态与5动作的表格型MDP，以及ViZDoom视觉迷宫；老虎机结果通常接近人工设计基线，但在50臂、500次交互时得分438.9，低于Gittins的463.7，表格型任务则在回合较少时领先、回合增加后优势逆转。视觉实验在5×5迷宫训练、独立生成的迷宫及9×9迷宫测试，最佳运行中小迷宫成功轨迹平均长度从首回合52.4降至第二回合39.1，大迷宫从180.1降至151.8，表明能够利用先前经验，但不同初始化差异明显，也存在遗忘目标位置的情况，报告将外层优化视为当前瓶颈。

**阅读价值：**为研究少量交互下的任务适应提供具体框架：区分跨任务权重学习与任务内隐藏状态更新，并用累计奖励、长短交互预算及跨回合轨迹变化检验探索和利用策略。

**证据与限制：**结果来自指定任务分布与模拟环境，不构成任意新任务上的泛化或最优性保证；视觉结果取多个运行中的最佳者，不能代表平均训练表现，快速适应也不意味着外层训练成本低。

[原文](https://arxiv.org/pdf/1611.02779)
