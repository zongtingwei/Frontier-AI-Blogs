---
article_id: 5a947d5726be99ccd04e
source_content_hash: de2d44f4546072bba89f2c739936d24808fb3eba2d97b3f008cf5f583c54e8bc
generated_at: '2026-11-16T15:45:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: de2d44f4546072bba89f
source_anchor: Sobolev Training exploits this property, and tries to match not only
  the output
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:16+00:00'
  source_content_hash: de2d44f4546072bba89f2c739936d24808fb3eba2d97b3f008cf5f583c54e8bc
  reading_scope: full_text
---

# Sobolev Training：用目标函数导数监督训练神经网络的方法报告

这份DeepMind技术报告提出Sobolev Training（ST），即在训练神经网络时除拟合目标函数值外，还同时匹配目标函数对输入的一阶（及更高阶）导数，从而把目标函数的额外信息编码进模型参数，提升精度、泛化与数据效率。理论上报告证明ReLU（或leaky ReLU）单隐层网络在Sobolev空间S1中是通用逼近器，且引入导数监督可降低样本复杂度；对多变量目标用Jacobian在单位球随机向量上的投影做随机近似以控制计算开销。实验涵盖三方面：(1)经典优化基准函数回归——七个基准中六个测试误差比常规训练低数个数量级，仅高频的Ackley函数在低数据量下例外；(2)Atari策略蒸馏（Pong、Breakout、Space Invaders，用A3C教师蒸馏到更小网络）——Sobolev蒸馏的策略与目标策略的动作预测误差和KL散度均显著更低，低数据量时差距更大；(3)合成梯度（Synthetic Gradients）训练——CIFAR-10三模块分割下达93.5% top 1（直接SG为79.2%，critic为93.2%），ImageNet ResNet50四分割下达87.4% top 5（常规critic为86.9%，无反传为38.0%），报告称这是首次用合成梯度训练大规模ImageNet模型。

**阅读价值：**可在模型蒸馏、网络压缩、策略蒸馏及合成梯度等可获取目标导数的场景中直接套用该训练目标；报告给出理论论证、随机投影近似以避免计算大Jacobian，并在补充材料提供CIFAR-10与ImageNet的网络结构、超参数等复现细节，便于评估在自己任务中引入导数监督的成本收益。

**证据与限制：**方法要求训练时能获得目标函数的导数（如目标本身是神经网络），对物理过程等仅有输入输出对的目标需用有限差分近似，可能引入额外误差；高频函数（如Ackley）在低数据量下效果不佳；合成梯度实验的学习率与退火日程按反传基线调优而非为解耦训练优化，且评测基于当时（2017年）的TensorFlow/Sonnet实现和所选网络结构，结果不必然推广到其他架构或任务。

[原文](https://arxiv.org/pdf/1706.04859)
