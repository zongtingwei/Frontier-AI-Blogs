---
article_id: eb6cf4cb96b16ab6e4ae
source_content_hash: 98bef777a230b383c638193c65e05d186b624d3ee9f0ccf06cd353c3ef38263d
generated_at: '2026-11-16T15:47:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 98bef777a230b383c638
source_anchor: obtaining top-1 error of 3.6% on CIFAR-10 and 20.3% when transferred
  to ImageNet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:14+00:00'
  source_content_hash: 98bef777a230b383c638193c65e05d186b624d3ee9f0ccf06cd353c3ef38263d
  reading_scope: full_text
---

# Hierarchical Representations for Efficient Architecture Search：层级表示与进化式神经架构搜索（ICLR 2018 报告）

报告提出用层级化遗传表示来描述神经架构：底层为六种原语操作（1×1 卷积、3×3 depthwise/可分离卷积、最大/平均池化、恒等映射），低层 motif 作为构件递归组装成高层 motif，顶层 motif 堆叠成完整网络。搜索在 CIFAR-10 上进行，将训练集分为 40K 训练与 10K 验证，以小模型（c0=16、N=1）训练 5000 步、对 4 次训练评估取平均准确率作为适应度；采用基于锦标赛选择（规模为种群 5%）的异步进化搜索，控制器负责选择与变异，200 个 GPU worker 评估候选架构，每个架构适应度计算约需 1 小时（P100）。7000 步进化后，最优架构在大模型（c0=64）上取得 CIFAR-10 测试集误差 3.75%±0.12%，增至 c0=128 时为 3.63%±0.10%；迁移到 ImageNet 取得 top-1 误差 20.3%、top-5 5.2%（64M 参数）。报告还展示仅 200 个随机样本的随机搜索约 1 小时即可达到接近结果（CIFAR-10 误差 4.04%），说明搜索空间设计的贡献不低于搜索算法本身。

**阅读价值：**可用于了解层级化搜索空间构造与异步进化搜索的具体实现细节（变异操作、多样化初始化、锦标赛选择、适应度方差处理），并作为架构搜索中搜索空间设计重要性的实证参考。

**证据与限制：**结果基于报告当时的图像分类任务和硬件设置（200 GPU、1.5 天进化搜索），未涉及其他任务；适应度计算对优化方差敏感，需 4 次重复训练平均；'最优'结论限于报告提交时已发表的进化类方法，报告自身注明后续研究（Real et al., 2018）已更新进展；未使用权重继承。

[原文](https://arxiv.org/pdf/1711.00436)
