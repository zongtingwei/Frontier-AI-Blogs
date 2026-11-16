---
article_id: 16583f1e24b10e15eeeb
source_content_hash: de009bd37a29ae7fdb991ab6410aac45d14220814362a9bafa3cba6d44d2f88d
generated_at: '2026-11-16T15:46:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: de009bd37a29ae7fdb99
source_anchor: it has low variance; (2) it safely uses samples collected from any
  behaviour policy, whatever
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:50+00:00'
  source_content_hash: de009bd37a29ae7fdb991ab6410aac45d14220814362a9bafa3cba6d44d2f88d
  reading_scope: full_text
---

# Retrace(λ)：安全高效的离策略回报型强化学习算法技术报告

报告提出 Retrace(λ)，一种基于回报的离策略强化学习算法，将截断为1的重要性采样比率用于 trace 系数 c_s = λ·min(1, π/µ)。作者将多种离策略算法（重要性采样、Q^π(λ)、Tree-backup(λ)）统一到同一算子形式下，证明对任意策略 π 和 µ，只要 c_s ∈ [0, π/µ]，对应算子在策略评估和控制设定下均为 γ-收缩映射，因此 Retrace(λ) 既安全（对任意离策略程度保证收敛）又高效（近在策略时不截断 trace，可利用完整回报）。控制设定下的在线算法在不依赖 GLIE 假设的条件下几乎sure收敛到 Q*，并作为推论首次证明 Watkins' Q(λ) 的收敛性。实验在 60 个 Atari 2600 游戏上基于 DQN 架构与经验回放进行，Retrace(λ=1) 平均得分 0.8698，是 30 个游戏上的最佳算法，优于 TB(λ)（0.8158，15 个游戏最佳）和 Q-Learning。

**阅读价值：**可用于理解离策略回报型学习算法的收敛性理论与设计权衡：报告给出统一算子框架下各算法方差、收敛保证与近在策略效率的对比表（Table 1），收缩映射证明思路可迁移到其他 trace 系数设计；实验设置（多线程 CPU 框架、62,500 转换/线程的回放记忆、超参数扫描结果）可作为复现参考。

**证据与限制：**理论结果依赖若干技术假设，包括 trace 系数的马尔可夫性、目标策略逐渐贪心且 ε_k→0、P^πk 与 P^πk∧µk 渐近可交换等，报告自己列出了去除这些假设为开放问题。实验为 60 个 Atari 2600 游戏、每配置 4 个随机种子，属 DeepMind 自报结果；λ=1 的优势被报告注明至少在确定性环境中成立；理论保证针对期望算子的收缩性，不直接等同于深度网络加函数逼近下的性能保证。

[原文](https://arxiv.org/pdf/1606.02647)
