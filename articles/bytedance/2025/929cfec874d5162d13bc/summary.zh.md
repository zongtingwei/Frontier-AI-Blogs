---
article_id: 929cfec874d5162d13bc
source_content_hash: 4bc6454bbe52cd20361354e0f54851094ce4855fd7fe608b39102fcb654f3acb
generated_at: '2026-12-16T04:23:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4bc6454bbe52cd203613
source_anchor: BFS-Prover achieves a state-of-the-art score of 72.95% on the MiniF2F
  test set
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:31+00:00'
  source_content_hash: 4bc6454bbe52cd20361354e0f54851094ce4855fd7fe608b39102fcb654f3acb
  reading_scope: full_text
---

# BFS-Prover 技术报告：面向 LLM 自动定理证明的可扩展 Best-First 树搜索

报告介绍 BFS-Prover，一个基于 Best-First 树搜索（BFS）的 Lean4 自动定理证明系统，挑战了 ATP 必须依赖 MCTS 和价值函数的观念。系统包含三项创新：(1) 专家迭代中的策略性数据过滤，每轮用宽度 32 的 beam search 剔除当前策略可解的简单定理，使训练数据集中于更难问题；(2) 利用 Lean 编译器错误自动构造正负状态-策略对，通过 DPO 精炼 7B 策略模型（基于 Qwen2.5-Math-7B），提升样本效率；(3) BFS 评分函数中加入长度归一化（score 除以 L^α，α 可调），缓解对长证明路径的固有偏差。训练语料约 90 万条无证明形式化命题，来自 NuminaMath-CoT 自动形式化、Mathlib 和 Lean-Workbook。系统用 Ray 实现分布式搜索，每台机器配 8 张 A100 80GB GPU 和 96 个并发 prover 实例。在 MiniF2F 测试集上，固定预算（2048×2×600）下得 70.83%±0.89%，多超参配置累计搜索达 72.95%，超过 DeepSeek-Prover-V1.5（63.5%）、InternLM2.5-StepProver（65.9%）和 HunyuanProver（68.4%），且无需 critic 模型。缩放实验显示 SFT 与 SFT+DPO 均随搜索 passes 呈对数级提升（SFT 从 pass@64 的 64.58% 升至 pass@2048 的 70.38%，SFT+DPO 从 64.98% 升至 70.83%），DPO 一致优于纯 SFT。报告另观察专家迭代中证明平均长度从 10.2 升至 16.7 个策略、策略 token 长度分布保持多样性而未塌缩。模型已在 Hugging Face 开源（ByteDance-Seed/BFS-Prover-V1-7B）。

**阅读价值：**为 LLM 自动定理证明研究提供了一个无需 MCTS 和价值函数的轻量级替代方案及其完整训练流程（专家迭代、DPO 负信号利用、长度归一化搜索）；72.95% 的 MiniF2F 累计成绩和对数缩放规律可用于对比新方法基线；开源 7B 模型可供复现实验；分布式 Ray 架构设计对大规模并行证明搜索工程有参考价值。

**证据与限制：**结果限于 Lean 4.7.0 环境和 MiniF2F 竞赛级数学题，不代表更广泛数学领域的证明能力。报告自述主要局限：当前仅用 7B 策略模型，可能限制学习更复杂推理模式；更大模型（32B/70B）会带来 GPU 内存、推理延迟和上下文窗口方面的计算挑战。性能随搜索 passes 呈对数缩放、收益递减，说明单纯增加搜索存在上限。文末附录中的 IMO 问题是附录展示样例，评测以 MiniF2F 数字为准。

[原文](https://arxiv.org/pdf/2502.03438)
