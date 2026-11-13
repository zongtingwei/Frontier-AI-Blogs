---
article_id: d84a2cab2dadc52309ed
source_content_hash: 8a5762b793e060de544fab6ca984025b99a56b8841169944abf45139550cfae1
generated_at: '2026-11-13T15:44:10+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 8a5762b793e060de544f
source_anchor: We expose the proof trace obtained from Coq as Python data structures,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:10+00:00'
  source_content_hash: 8a5762b793e060de544fab6ca984025b99a56b8841169944abf45139550cfae1
---

# GamePad：面向 Coq 定理证明的机器学习环境

报告介绍 GamePad，通过修改 Coq 的策略解释器记录中间证明状态，将证明树、步骤及中层和内核层表达式转为 Python 数据结构，并提供交互接口生成证明；证明检查器保持不变，模型结合表达式树结构与变量作用域构建嵌入，借助嵌入共享和动态批处理降低计算开销。简单代数改写实验以400个定理训练，在50个独立测试表达式上，单步策略预测准确率为95%，但无回溯的贪心生成仅完成14个证明；允许确定性程序修复失败步骤后才完成全部50个，平均每个证明需修复一步。真实数据实验从 Feit-Thompson 形式化证明提取1602个引理、83478个证明状态，按引理以8∶1∶1划分数据，避免同一证明内部状态相关性造成过度乐观评估；内核层 TreeLSTM 的剩余步骤分档与策略类别预测准确率分别为68.44%和60.63%，优于常数及 SVM 基线，但这些分类结果不代表已能自动完成该数学定理的证明。

**阅读价值：**可作为构建 Coq 证明轨迹数据集、比较结构化状态表示及策略预测模型的参考；单步准确率与完整证明成功率的差距，也为设计端到端评估提供具体案例。

**证据与限制：**端到端生成仅验证了人工设计的简单改写任务，未使用回溯；真实证明实验主要评估分类，参数预测仅涉及局部上下文标识符，未合成任意 Coq 项或 have 所需的新命题，强化学习与更复杂搜索仍属后续方向。

[原文](https://arxiv.org/pdf/1806.00608)
