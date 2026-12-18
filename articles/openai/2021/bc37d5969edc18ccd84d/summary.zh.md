---
article_id: bc37d5969edc18ccd84d
source_content_hash: 4926c64c447ffee8e527ea9fe8402b79de3447bd125a9d5e06e60663b78b460d
generated_at: '2026-12-18T01:57:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4926c64c447ffee8e527
source_anchor: predict which out of a set of 32,768 randomly sampled text snippets,
  was actually paired with it
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:07+00:00'
  source_content_hash: 4926c64c447ffee8e527ea9fe8402b79de3447bd125a9d5e06e60663b78b460d
  reading_scope: full_text
---

# CLIP:通过自然语言监督连接文本与图像的零样本视觉分类模型

博客介绍CLIP（Contrastive Language–Image Pre-training），该模型从互联网上大量图文对中学习视觉概念，训练任务是给定图像后从32,768个随机采样的文本片段中预测实际配对的文本。应用时只需向文本编码器提供类别名称即可完成多种视觉分类任务，无需针对基准直接优化；官方报告其在ImageNet上零样本匹配ResNet-50性能且不使用128万标注样本，并将鲁棒性差距最多缩小75%。对比目标在中小规模实验中比图像到文本方法在零样本ImageNet分类上效率高4至10倍，采用Vision Transformer再获得3倍计算效率提升，最佳模型在256块GPU上训练两周。

**阅读价值：**可用于理解基于图文对比学习的零样本分类方法：对新分类任务只需提供类别名称即可生成线性分类器；博客还报告其在30多个数据集上的零样本表现及线性探针评估结果，可作为多模态预训练与鲁棒性研究的方法参考。

**证据与限制：**博客自述的局限包括：CLIP在计数、估计最近车辆距离等抽象或系统性任务上仅略优于随机猜测；在汽车型号、飞机变体、花卉物种等细粒度分类上不及专用模型；对MNIST手写数字零样本仅88%准确率（人类为99.75%）；对预训练分布外图像泛化差，且零样本分类器对措辞敏感，需反复尝试提示工程。博客还报告在FairFace标签中加入'criminal'等词时0-20岁人群被归入恶劣类别约32.3%，加入'child'后降至约8.7%；名人识别top-1准确率在100选1时为59.2%、1000选1时为43.3%，不及现有生产级模型。以上均为官方当时自报数据。

[原文](https://openai.com/index/clip)
