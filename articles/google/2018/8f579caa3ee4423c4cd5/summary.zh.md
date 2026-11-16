---
article_id: 8f579caa3ee4423c4cd5
source_content_hash: 25b910fc4cca7bfa95213751ac836d7e917cf3566e863f69f3376a2a62f291c1
generated_at: '2026-11-16T15:45:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 25b910fc4cca7bfa9521
source_anchor: 'achieved a median normalised score of 110% and

  on DmLab-30, where it achieved a mean score of 72.8%'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:56+00:00'
  source_content_hash: 25b910fc4cca7bfa95213751ac836d7e917cf3566e863f69f3376a2a62f291c1
  reading_scope: full_text
---

# PopArt-IMPALA：基于自适应归一化的多任务深度强化学习技术报告

该报告提出将 PopArt 归一化扩展到 actor-critic 设置，得到对奖励尺度和稀疏性尺度不变的更新算法 PopArt-IMPALA，以解决多任务强化学习中不同任务回报量级差异导致的更新失衡问题。方法在 IMPALA 分布式架构上实现，每个任务使用独立的价值输出头和归一化统计量，策略网络不依赖任务索引，训练时仅用价值头降低方差，评测时策略完全任务无关。在 Atari-57 上，PopArt-IMPALA 带奖励裁剪的中位人类归一化分数达 110.7%（无裁剪为 107.0%/101.5%），而基线 IMPALA 分别为 59.7% 和接近 0%；在 DmLab-30 上测试分数为 72.8%，基线为 58.4%。报告称这是首次单一智能体在 57 个 Atari 游戏上超过中位人类水平，并额外引入更大动作集以修复 DmLab 部分关卡无法求解的问题。结合像素控制辅助任务后，约 2B 帧即可匹配原 PopArt-IMPALA 的最终性能，数据效率显著提升。消融实验（MultiHead-IMPALA）表明性能提升来自自适应归一化而非网络容量增加。

**阅读价值：**适合研究多任务强化学习、自适应归一化和分布式 actor-critic 训练的读者。报告给出了从单任务 PopArt 到多任务尺度不变更新的完整推导（含输出保持的参数变换公式）、实现细节（β=3×10⁻⁴、σ 裁剪范围 [0.0001, 1e6]）、网络架构、动作离散化和 PBT 超参数设置，并开源了 IMPALA 实现，可用于复现或在自己的多任务智能体中移植归一化方案。报告还展示了归一化统计量随训练动态变化的可视化，便于理解不同游戏回报量级的差异（如 crazy climber 的 µ 超过 2500，bowling 不超过 15）。

**证据与限制：**结果限于 Atari-57（含裁剪/未裁剪两种奖励设置）和 DmLab-30 两个模拟基准，报告作者也指出并行学习在模拟之外（如真实机器人）实现较复杂。DmLab-30 分数为封顶 100% 的人类归一化均值，且报告使用的 IMPALA 基线动作集强于原论文，与原论文结果不可直接比较。像素控制实验为 3 次 PBT 重复实验的区间，报告未提供方差统计细节；所有结论为报告当时的评测结果。

[原文](https://arxiv.org/pdf/1809.04474)
