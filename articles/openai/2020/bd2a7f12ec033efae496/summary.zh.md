---
article_id: bd2a7f12ec033efae496
source_content_hash: 49c8af5d19783534eb5ecd45219ee94365258611a209aa6adf41235a68527ed2
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: We study empirical scaling laws for language model performance on the
  cross-entropy loss.
validation: schema, Chinese text, exact source anchor, source version
---

# 神经语言模型的规模定律

研究以交叉熵损失衡量语言模型性能，发现损失与模型规模、数据规模及训练计算量呈经验幂律关系，部分趋势跨越七个以上数量级。摘要指出，在较宽范围内，网络宽度和深度等架构细节影响较小，过拟合与训练速度也可用简单关系描述。根据这些关系，固定计算预算下的高效方案倾向于使用更大模型、相对适量的数据，并在充分收敛前停止训练。

**阅读价值：**为理解模型、数据和算力之间的取舍，以及规划固定预算下的训练规模与停止时机提供研究参考。

**证据与限制：**提供内容仅为摘要，未列出拟合方程、实验配置和适用边界；结论针对交叉熵与所研究范围，不能直接推广到所有任务质量指标。

[原文](https://openai.com/index/scaling-laws-for-neural-language-models)
