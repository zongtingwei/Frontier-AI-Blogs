---
article_id: 994b9539f35515e9c341
source_content_hash: b1fde24148b37d449ec416ca06af54043a870f57cce3527ab6debd80dfece9de
generated_at: '2026-12-18T02:47:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b1fde24148b37d449ec4
source_anchor: deep linear networks—as implemented using floating-point arithmetic—are
  not actually linear
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:40+00:00'
  source_content_hash: b1fde24148b37d449ec416ca06af54043a870f57cce3527ab6debd80dfece9de
  reading_scope: full_text
---

# 深层线性网络中的非线性计算

博客介绍,float32 浮点数在最小可表示数附近因下溢（underflow）将小于 1e-38 量级的数映射为零，使理论上等价于单层的深层线性网络在浮点实现中具有实际非线性。由于反向传播无法感知这种最小编号的非线性，作者用进化策略（ES）估计梯度，训练让激活值足够小以进入非线性区间，在 MNIST 上达到超过 99% 训练准确率和 96.7% 测试准确率，而普通反向传播训练的同一线性网络为 94% 训练、92% 测试。博客当时提及可扩展到循环网络及语言建模、翻译等任务的设想。

**阅读价值：**帮助理解浮点算术在零附近的下溢行为如何引入隐含非线性，说明 TensorFlow 默认以 ftz=true 关闭 denormals 时非矩阵乘运算隐含非线性；可作为研究数值精度与优化方法（如无需符号微分的 ES）时的参考。

**证据与限制：**实验仅限当时在启用下溢的 float32 环境下、MNIST 及作者所给网络结构上的结果；denormals 是否开启随硬件和框架而异，效果依赖激活值被控制到足够小的量级；扩展到循环网络和其他任务仅为博客当时的设想，未提供实验证据。

[原文](https://openai.com/index/nonlinear-computation-in-deep-linear-networks)
