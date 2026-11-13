---
article_id: 994b9539f35515e9c341
source_content_hash: 1f41af8c75bfa09c069d01e33134260ae1c9055dd3a8bde77b1685b18086352c
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: Using ES we can indeed exploit the near-zero behavior of float32 as
  a computational nonlinearity.
validation: schema, Chinese text, exact source anchor, source version
---

# 深层线性网络中的非线性计算

文章展示，在特定浮点运算与极小数值范围下，理论上的深层线性网络可利用下溢等数值效应执行非线性计算。由于自动微分难以捕捉这些效应，研究使用进化策略搜索参数，并让激活值进入 float32 的非线性区域。官方报告，同一网络在 MNIST 上的测试准确率由反向传播训练时的92%提升至该方法下的96.7%，训练准确率则超过99%。

**阅读价值：**提醒研究者检查数学模型与数值实现之间的差异，并为研究浮点行为、无梯度优化及实验可复现性提供具体案例。

**证据与限制：**结果依赖极小激活值及特定浮点处理设置；MNIST 结果不证明一般任务均受益，语言建模等扩展在文中仍是设想。

[原文](https://openai.com/index/nonlinear-computation-in-deep-linear-networks)
