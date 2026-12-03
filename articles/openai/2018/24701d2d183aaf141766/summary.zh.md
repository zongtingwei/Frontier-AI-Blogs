---
article_id: 24701d2d183aaf141766
source_content_hash: 786ff13a14708e969db8a2e7c633c486f8c089e3c9ef4fa91f1cd304a489c44f
generated_at: '2026-12-03T02:48:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 786ff13a14708e969db8
source_anchor: Iterated Amplification can efficiently learn complex behaviors
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:48:06+00:00'
  source_content_hash: 786ff13a14708e969db8a2e7c633c486f8c089e3c9ef4fa91f1cd304a489c44f
  reading_scope: full_text
---

# Iterated Amplification：通过放大弱专家监督强学习者的技术报告

该报告提出 Iterated Amplification 训练策略：允许人类专家 H 调用当前智能体 X 的多个副本，将复杂问题分解为子问题并用子答案合成答案，构成 AmplifyH(X) 作为训练信号；X 通过监督学习模仿该复合系统，无需外部奖励函数。为降低人类负担，另训练人类预测器 H′ 模仿 H 的分解与组合决策，X 从 AmplifyH′(X) 学习。模型基于 Transformer 编码器-解码器架构，实验在 5 个组合式算法任务上进行（置换幂、顺序赋值求值、通配符搜索、最短路径、并查集），用硬编码分解算法替代真人，任务难度从 8 课程式增至 64。结果显示 Iterated Amplification 能有效学会这些复杂行为，相比直接用真值标签的监督学习至多有适度减速，每问题约需两倍计算量；但学习分解仅需数千至两万余次 oracle 调用，远少于监督学习所需的数千万样本。报告强调实验做了多项简化：用硬编码算法替代人类分解、任务存在算法化训练信号、X 仅用监督学习训练，因此结果不能说明真实世界中人类能否有效分解复杂任务。

**阅读价值：**适合想了解 AI 对齐中无外部奖励函数训练方法的研究者：报告详述了 Iterated Amplification 的训练流程、四路并行数据生成机制、任务分解示例（如交通系统设计评估）及 Transformer 实现细节与超参数，可作为递归放大类方法的原始文献参考。

**证据与限制：**实验仅覆盖可算法分解的组合式玩具任务，人类由硬编码算法替代，无法证明该方法在真实复杂任务上的可行性；样本复杂度在现实任务中预计大幅增加；报告本身声明移除这些简化属于未来工作，结论属参考价值。

[原文](https://arxiv.org/pdf/1810.08575)
