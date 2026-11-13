---
article_id: 5edfbdd1919bd478e696
source_content_hash: a9086c1160e70d92c34e46239f32570f22f68ecf0b2a2f413652fb64649d9217
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: Our approach is based on convolutional autoregressive models and variational
  autoencoders.
validation: schema, Chinese text, exact source anchor, source version
---

# 利用时间片段模型进行预测与控制

文章摘要提出以状态和动作的时间片段为单位学习复杂非线性系统动力学的方法，根据过去状态、过去动作及计划中的未来动作，预测未来状态轨迹分布，并学习动作轨迹的潜在先验。方法结合卷积自回归模型与变分自编码器，旨在表达不确定性及碰撞、传感噪声和动作延迟的影响。作者报告了长时域预测能力，并将模型用于可微轨迹优化与基于模型的策略优化。

**阅读价值：**为需要长时域预测和控制的研究提供建模参考，尤其适合思考如何联合表示未来轨迹、不确定性及动作先验。

**证据与限制：**内容仅为摘要，未列出具体系统、预测误差、样本效率数值或实体实验，无法据此判断实际控制性能和适用边界。

[原文](https://openai.com/index/prediction-and-control-with-temporal-segment-models)
