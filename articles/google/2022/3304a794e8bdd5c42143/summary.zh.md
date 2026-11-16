---
article_id: 3304a794e8bdd5c42143
source_content_hash: c74fb50fca2d571c36366ebc576cdccde5e97b311e183ddac6b580e3b9d17e18
generated_at: '2026-11-16T15:44:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c74fb50fca2d571c3636
source_anchor: catastrophic forgetting is prevented by instantiating a new neural
  network (a column) for each task
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:59+00:00'
  source_content_hash: c74fb50fca2d571c36366ebc576cdccde5e97b311e183ddac6b580e3b9d17e18
  reading_scope: full_text
---

# Progressive Neural Networks：渐进式网络实现持续学习与迁移

该报告提出渐进式网络（Progressive Networks）：每个新任务实例化一个新列（column），旧列参数冻结，通过带adapter的非线性侧向连接从旧列特征提取有用信息，从架构设计上避免灾难性遗忘。评测基于A3C框架，覆盖三个强化学习域：Pong变体、随机Atari游戏序列和3D迷宫Labyrinth。结果以迁移分数衡量，如Pong域两列渐进网络平均迁移分数为209%（对照单列基线100%，全模型微调基线3为181%），Labyrinth达491%；Atari上12个目标任务中8个出现正迁移，优于只在5个中正迁移的预训练-微调基线。报告还提出基于Fisher信息的平均Fisher敏感性（AFS）与扰动分析（APS）来定位迁移发生的层次，发现低层感知与高层控制层均可发生迁移，正迁移出现在对源特征依赖与学习新特征之间的平衡点。附录分析显示新增列的实际容量利用率随列数增加而下降，参数呈二次增长。

**阅读价值：**可作为持续学习与多任务强化学习的经典架构参考：了解如何用列冻结加侧向连接避免遗忘，如何用Fisher敏感性分析迁移发生的位置，以及设计侧向adapter做维度缩减的工程细节。

**证据与限制：**报告为Google DeepMind的研究论文（arXiv:1606.04671），实验限于A3C强化学习环境（Pong变体、Atari、Labyrinth）；参数随任务数二次增长，推理时需已知任务标签选择列，作者指出压缩、剪枝与任务识别留待后续工作；结论为当时实验结果，不代表方法在当前其他场景有效。

[原文](https://arxiv.org/pdf/1606.04671)
