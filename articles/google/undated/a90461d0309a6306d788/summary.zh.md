---
article_id: a90461d0309a6306d788
source_content_hash: d82df93116e2818b97e06f9635d9c86fc0bd17c2f06f53dfa4ec0efd19a1ab77
generated_at: '2026-11-16T15:48:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d82df93116e2818b97e0
source_anchor: Reactor reaches state-of-the-art performance after 200 million frames
  and less than a day of training
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:19+00:00'
  source_content_hash: d82df93116e2818b97e06f9635d9c86fc0bd17c2f06f53dfa4ec0efd19a1ab77
  reading_scope: full_text
---

# The Reactor：快速且高样本效率的Actor-Critic强化学习智能体（ICLR 2018会议论文）

该ICLR 2018会议论文提出Reactor智能体，结合离策略经验回放的样本效率与异步并行训练的时间效率。核心贡献包括：一是Distributional Retrace(λ)，将多步离策略更新引入分布式强化学习，可推广到其他多步策略评估算法；二是β-LOO策略梯度算法，以动作值作为基线并用截断的1/µ系数在偏差与方差间折中，报告称其优于TISLR；三是基于序列的优先回放（lazy初始化与Contextual Priority Tree，基于AVL树，插入、删除、采样复杂度O(ln n)），利用TD误差的时间相关性为未采样序列估计优先级。架构上采用LSTM处理观测、策略与Q网络分别使用独立LSTM共享卷积层、阻断策略头梯度，在10+1或20+1个工作机上分布式训练。评测在57个Atari 2600游戏上进行：2亿帧训练下，随机human starts评估中Reactor的中位人类归一化分数为1.65，超过Rainbow的1.53；no-op starts下Reactor为1.87，低于Rainbow的2.31。消融实验表明优先回放贡献最大，分布式版本在human starts泛化更好。训练用10台机器不到2天，20台机器不到1天即可达到报告所称的当时最先进水平。

**阅读价值：**适合强化学习研究者了解如何将Retrace离策略修正、分布式价值估计与优先序列回放结合到actor-critic框架中；附录中β-LOO偏差分析、Contextual Priority Tree实现细节及与Rainbow在n-step更新、探索机制上的系统对比，可为设计高样本效率agent提供具体参考。

**证据与限制：**结果基于57个Atari 2600游戏的固定单一随机种子，作者指出未做跨种子的广泛比较；超参数仅在7个游戏子集上调优，未优化批大小、序列长度和优先化超参数；human starts与no-op starts两套评估结果不同，ACER对比分数来自其论文曲线且作者注明因累积最大化处理方式不可直接比较；训练时间依赖10-20个工作机的分布式架构，结论限于该评测环境。

[原文](https://arxiv.org/pdf/1704.04651)
