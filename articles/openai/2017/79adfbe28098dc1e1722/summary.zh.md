---
article_id: 79adfbe28098dc1e1722
source_content_hash: a050afc7096e680d7f22c3af0c2baadfe99a92300ec1683ddbf969c20d7df741
generated_at: '2026-11-13T15:46:00+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: a050afc7096e680d7f22
source_anchor: we sample tasks according to the absolute value of the slope of the
  learning curve
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:00+00:00'
  source_content_hash: a050afc7096e680d7f22c3af0c2baadfe99a92300ec1683ddbf969c20d7df741
---

# 教师—学生课程学习：按学习进展自动分配训练任务

报告提出教师—学生课程学习框架TSCL，将教师选择训练子任务建模为部分可观测马尔可夫决策过程，教师只观察学生得分，以各任务表现改善的总和作为优化目标，并通过学习曲线斜率的绝对值同时关注进步较快和正在遗忘的任务。报告设计Online、Naive、Window与Sampling四类启发式算法，利用移动平均、线性回归或近期奖励抽样估计学习进展，在LSTM十进制加法中以达到99%验证准确率所需训练步数比较课程，三次随机种子实验显示，一维九位数加法的自动课程超过均匀采样和人工基线，而二维任务中均匀采样已具竞争力、人工课程更难超越，没有统一最优算法。Minecraft实验以PPO训练视觉导航策略，在五个预设子任务中仅测试Window算法，其最终任务表现接近人工课程，直接训练最终任务未取得进展，报告摘要称学习较均匀采样快一个数量级；但实验另加倒退惩罚，并剔除部分失败运行，展示结果仅来自成功运行，限制了对稳定性及加速幅度的解释。

**阅读价值：**为已有离散子任务集合的训练提供动态采样参考，减少人工排序、掌握阈值与复习比例的设计工作；也展示了如何用验证准确率或回合奖励构造课程反馈，以及为何应保留均匀采样基线。

**证据与限制：**子任务必须预先给定，连续任务参数和自动生成子任务尚未验证；优化所有任务表现依赖中间能力能迁移至最终任务的假设。实验覆盖范围有限，Minecraft只比较一种教师算法且筛除了失败运行，不能将报告中的加速概括为普遍效果。

[原文](https://arxiv.org/pdf/1707.00183)
