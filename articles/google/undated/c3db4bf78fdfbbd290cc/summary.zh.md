---
article_id: c3db4bf78fdfbbd290cc
source_content_hash: 8fb8b369d2beddb97efc6bb98909c5bd68c3181007ec8431e754a138384494e4
generated_at: '2026-11-16T15:48:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8fb8b369d2beddb97efc
source_anchor: propose a novel algorithm for deriving a pseudo-count from an arbitrary
  density model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:33+00:00'
  source_content_hash: 8fb8b369d2beddb97efc6bb98909c5bd68c3181007ec8431e754a138384494e4
  reading_scope: full_text
---

# 统一基于计数的探索与内在动机：NIPS 2016 论文的伪计数方法

这是 Google DeepMind 发表于 NIPS 2016 的会议论文。论文针对非表格（non-tabular）强化学习中的探索问题，提出从任意密度模型中推导伪计数（pseudo-count）的新算法：通过密度模型对某状态的前后两次预测概率（编码概率与重编码概率）解出该状态的伪计数，从而将基于访问计数的探索方法推广到大状态空间。论文证明了伪计数与信息增益、预测增益之间的关系（定理1：预测增益介于信息增益与伪计数倒数的上界之间），并给出伪计数与真实计数比值的渐近分析（定理2）。实验中使用简化的像素级 CTS 密度模型为 Atari 2600 原始像素生成伪计数，转化为 β=0.05 的探索奖励，结合修改版 Double DQN：在 Montezuma's Revenge 上，5000万帧训练后智能体稳定通过第一层的15个房间（共24间），单次运行在1亿帧时达到6600分，超过此前已发表结果；在 Freeway、Venture 等难探索游戏上也有显著提升。在 A3C 上加入该奖励（A3C+）训练全部60款游戏后，未超过随机水平的游戏从15款降至10款，中位数性能也优于基线。

**阅读价值：**为在稀疏奖励、难以探索的环境中应用计数式探索提供了可直接实现的方法：用密度模型（如 CTS）从原始像素估计伪计数并转化为探索奖励；论文还给出伪计数与信息增益的理论联系及渐近一致性条件，可用于设计新的探索奖励并理解其理论保证。

**证据与限制：**实验仅覆盖 Atari 2600（通过 ALE）游戏，论文聚焦可数状态空间，连续情形的伪计数定义尚未验证；伪计数是真实计数的近似，其比值与真实计数比例存在偏差；理论保证主要在表格情形下成立，非表格情形作者仅表示有希望证明类似结果；DQN 与密度模型学习速率不匹配问题文中未解决。

[原文](https://proceedings.neurips.cc/paper_files/paper/2016/file/afda332245e2af431fb7b672a68b659d-Paper.pdf)
