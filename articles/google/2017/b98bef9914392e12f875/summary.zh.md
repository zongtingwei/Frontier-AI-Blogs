---
article_id: b98bef9914392e12f875
source_content_hash: a2545a6e7f32cc458c038ad8ed157604a43c2df3ed58586692c8fcd24ab37164
generated_at: '2026-11-16T15:48:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a2545a6e7f32cc458c03
source_anchor: Automated Curriculum Learning for Neural Networks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:33+00:00'
  source_content_hash: a2545a6e7f32cc458c038ad8ed157604a43c2df3ed58586692c8fcd24ab37164
  reading_scope: full_text
---

# Automated Curriculum Learning 技术报告：用多臂老虎机自动选择神经网络训练课程

该报告（arXiv:1704.03003，Graves 等，Google DeepMind）提出自动课程学习方法：将网络从每个训练样本中的学习进度作为奖励信号，交由非平稳多臂老虎机算法 Exp3.S 决定各任务间的随机课程策略，无需人工设定任务难度阈值。报告定义了两类进度信号：损失驱动的 prediction gain 系列（PG、GPG、SPG、TPG、MPG）和基于最小描述长度原理新提出的 complexity gain 系列（VCG、GVCG、L2G、GL2G），并给出偏误分析（如 PG 含梯度方差项、SPG 无偏但方差更高），奖励通过分位数自适应缩放到 [-1,1]。实验在堆叠 LSTM 上进行三组课程：n-gram 生成文本的字符级语言建模、repeat copy（序列长度与重复次数各 1-13，共 169 个任务）以及 bAbI 20 个问答任务（每任务生成 1M 故事），每组重复 10 次随机种子，对比固定均匀采样策略和直接训练目标任务。结果显示该方法可显著加速学习，某些情况下达到合格性能所需时间约减半：repeat copy 中 GVCG 使 VI 训练达到目标的速度约为均匀采样的两倍，且策略先练短序列高重复再练长序列低重复，解耦两个难度维度；bAbI 上 PG 在学习速度和完成任务数上优于均匀采样，并能发现任务间的隐式排序。

**阅读价值：**为设计自动课程学习提供可复用的进度信号定义（含数学推导与偏误分析）和完整的算法流程；可据此在多任务训练中选择合适的 gain 信号（最大似然训练优先 prediction gain，变分推断训练优先 GVCG），替代人工设定的任务晋级阈值；偏误分析部分有助于理解 PG/GPG/SPG 之间的偏差-方差权衡。

**证据与限制：**结果限于报告中的三组合成任务（n-gram 文本、repeat copy、bAbI）与 LSTM 架构，未验证真实大规模数据或其他模型；报告自己指出均匀采样是出乎意料强的基线，原因可能是隐式课程效应；部分信号表现不佳（GPG、L2G 在 repeat copy 上差于均匀采样，VCG 在 bAbI 上表现差且作者表示原因不明）；变分推断在 bAbI 上整体拖慢训练；报告结论基于 2017 年当时的实验设置。

[原文](https://arxiv.org/pdf/1704.03003)
