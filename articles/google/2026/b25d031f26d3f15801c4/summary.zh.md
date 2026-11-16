---
article_id: b25d031f26d3f15801c4
source_content_hash: 94287f951d985ddac8fcbeee003f01348798f1a11751e3fd67bdc9beb3098f0f
generated_at: '2026-11-16T15:42:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 94287f951d985ddac8fc
source_anchor: It was trained in supervised fashion, providing both off-the-shelf
  classification scores for thousands of vocalizing species
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:43+00:00'
  source_content_hash: 94287f951d985ddac8fcbeee003f01348798f1a11751e3fd67bdc9beb3098f0f
  reading_scope: full_text
---

# Perch 2.0：生物声学监督预训练模型技术报告

报告介绍Google DeepMind的生物声学预训练模型Perch 2.0。训练数据由Xeno-Canto、iNaturalist、Tierstimmenarchiv和FSD50K四个标注音频数据集组成，共约154万条录音、14,795个类别，从上一版仅鸟类扩展到多类群（鸟类约137万条，另含两栖、昆虫、哺乳类等）。模型基于EfficientNet-B3（约1200万参数），以5秒32kHz音频的对数梅尔谱图为输入，训练目标包括物种分类交叉熵、以原型学习分类器（ProtoPNet）为教师、线性分类器为学生的自蒸馏，以及预测音频窗口来源录音的source prediction（DIET）自监督辅助损失；并引入可混合两个以上音源、输出multi-hot标签的mixup泛化。超参用Vizier两阶段搜索。结果显示Perch 2.0在BirdSet和BEANS基准上取得当时最优成绩（如BirdSet ROC-AUC约0.908），且几乎无海洋训练数据却在海洋少样本迁移任务上超过Surf Perch和Multispecies Whale等专门模型（DCLDE 2026物种任务0.977）。报告还提出假设解释细粒度物种分类为何是稳健的预训练任务，并证明降低标签粒度会持续损害迁移性能。

**阅读价值：**了解生物声学监督预训练模型的完整训练配方（数据、架构、损失与超参搜索），可直接借鉴其自蒸馏与source prediction损失设计；其嵌入可用于物种分类、一次检索和少样本迁移等下游声学监测工作流。

**证据与限制：**评测基于报告撰写时的BirdSet、BEANS等基准与线性/原型探针协议，未做嵌入模型微调；训练数据以鸟类为主，海洋录音极少；监督优于自监督的结论是作者基于当前数据规模的假设，非普遍证明。

[原文](https://arxiv.org/pdf/2508.04665)
