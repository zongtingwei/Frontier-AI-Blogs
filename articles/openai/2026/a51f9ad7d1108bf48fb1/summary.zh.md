---
article_id: a51f9ad7d1108bf48fb1
source_content_hash: e054458d1b96c03cc6990d83cfa1d9fd26a44db8c3503197294342594ce0ecf6
generated_at: '2026-11-13T15:24:49+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: e054458d1b96c03cc699
source_anchor: The KL penalty is therefore exactly the average entropy removed by
  watermarking.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:24:49+00:00'
  source_content_hash: e054458d1b96c03cc6990d83cfa1d9fd26a44db8c3503197294342594ce0ecf6
---

# textGrain 技术报告：以熵预算校准语言模型文本水印

报告将文本水印建模为词元与密钥随机量之间的最优传输耦合，使用基于 Gumbel 随机变量的代价和 KL 正则项，并证明相对独立分布的 KL 散度等于平均采样熵损失，从而以预算 β 控制嵌入信号所消耗的随机性；实现时先将词表分块，再选择块并按块内原始相对概率采样，以降低优化维度。求解器交替执行 Sinkhorn 更新与正则强度调整，在采样前修正边缘分布并报告实际熵损失及收敛状态；检测器依据文本、密钥及一致的水印配置重建分数，无需生成模型或熵预算，仅计入不同上下文窗口的首次出现，在理想独立性假设下以 Gamma 分布校准误报率。报告还证明共享密钥的推测采样在规定条件下保持目标模型的水印输出分布，但未提供检测能力、抗改写性或运行加速的实测结果，且平均熵保证不适用于每个固定密钥或单次条件分布，有限迭代也可能超出请求预算。

**阅读价值：**为实现可调采样多样性的文本水印提供目标函数、数值求解流程和检测统计量，可用于检查实际熵损失、边缘分布误差及推测采样的概率一致性，并明确部署校准需要验证的假设。

**证据与限制：**主要证据为数学推导和条件性保证。完整序列分布保持需要逐步条件均匀性，重复上下文可能破坏该条件；固定部署密钥与有限精度下的误报率需要实证校准，不能直接继承其他 Gumbel 水印的检测效力结论。

[原文](https://cdn.openai.com/pdf/e9508624-d767-41b6-a26d-e34ca798ada6/textgrain-entropy-calibrated-watermarking-for-language-model-text.pdf)
