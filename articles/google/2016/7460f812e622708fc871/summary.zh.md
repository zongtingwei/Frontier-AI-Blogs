---
article_id: 7460f812e622708fc871
source_content_hash: 7ad490494ec6189eb156e07b45e6f87ce134b659632d4ea72c36936e1292661b
generated_at: '2026-11-19T05:31:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7ad490494ec6189eb156
source_anchor: saves 95% of memory usage while using only one third more time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:51+00:00'
  source_content_hash: 7ad490494ec6189eb156e07b45e6f87ce134b659632d4ea72c36936e1292661b
  reading_scope: full_text
---

# 基于动态规划的记忆高效BPTT训练算法报告

报告提出降低循环神经网络BPTT训练内存消耗的算法。核心思想是用动态规划在缓存中间结果与重计算之间寻找最优权衡，可在几乎任意用户设定的内存预算内拟合，并最小化计算成本。报告给出三种变体：仅存隐状态的BPTT-HSM、仅存内部状态的BPTT-ISM、混合两者的BPTT-MSM，均采用分治递归策略。理论方面给出BPTT-HSM的上界C(t,m) ≤ mt^(1+1/m)及短序列情形C(t,m) ≤ (a+1)t。实验用256到256的LSTM、batch size 64测执行时间：序列长度1000时节省95%内存，每迭代时间仅比标准BPTT多约三分之一。与Chen等的√t算法对比，本方法在相同计算成本下内存更省，且BPTT-MSM保证不劣于其策略。附录给出伪代码、证明及向链状深度前馈网络的扩展（动态规划需三维数组，长序列求解可能不实用）。

**阅读价值：**为在GPU等受限显存上训练长序列RNN提供可证明最优的内存-计算权衡策略，可根据任意内存预算预先计算执行策略（一次性开销），附录伪代码可直接用于实现，扩展章节还说明适用于链状结构深度网络。

**证据与限制：**计算成本理论以forward操作数计，实际时间还受backward操作影响；实测仅基于单个LSTM配置（256输入/输出、batch 64），未涉及其他架构或任务性能；策略求解O(t·m)，深度网络扩展需三维数组且数百层以上可能不实用；结论以2016年报告为准。

[原文](https://arxiv.org/pdf/1606.03401)
