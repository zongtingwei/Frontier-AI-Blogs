---
article_id: f46017bf5f77e5177263
source_content_hash: ffc0743ea0c729f0542c7bd2f41bce764ad2fd2bb46e44fbdbc56fc45fb62ee6
generated_at: '2026-11-13T15:36:59+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: ffc0743ea0c729f0542c
source_anchor: the EMA decay rate for the teacher network should always be zero for
  CT
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:36:59+00:00'
  source_content_hash: ffc0743ea0c729f0542c7bd2f41bce764ad2fd2bb46e44fbdbc56fc45fb62ee6
---

# 一致性模型直接训练的改进方法与图像生成评估

报告提出改进一致性训练iCT，让模型直接从数据学习单步或少步生成，无需预训练扩散模型进行蒸馏；理论反例指出，教师与学生参数不一致时，原有渐近目标可能失去数据分布的学习信号，因此取消训练目标中教师网络的指数移动平均，但保留用于推理的学生参数平均。方法以Pseudo-Huber损失替代依赖预训练特征的LPIPS，结合噪声间隔倒数加权、较低敏感度的噪声嵌入、dropout、定期翻倍的离散化课程及对数正态噪声采样，消融实验显示这些调整改善样本质量，Pseudo-Huber对应的参数更新范数方差也较低。加深网络的iCT-deep在无条件CIFAR-10和类别条件ImageNet 64×64上的单步FID分别为2.51和3.25，两步降至2.24和2.77，优于报告所列既有一致性训练及蒸馏结果；不过最佳成绩同时使用更深网络和更大批量，实验仅覆盖这两个图像基准，不能据此认定高分辨率任务或训练总成本也有同等收益。

**阅读价值：**为复现少步图像生成提供可逐项验证的训练改动，尤其有助于区分教师参数更新与推理参数平均，研究无需LPIPS的损失设计，以及离散化粒度和噪声采样对生成质量的影响。

**证据与限制：**主要消融在CIFAR-10上进行，跨方法比较多数引用既有报告结果，并排除了部分使用ImageNet预训练特征的GAN；FID等指标衡量基准样本分布，不能直接代表实际应用质量，单步网络评估次数也不等于端到端耗时或训练成本。

[原文](https://arxiv.org/pdf/2310.14189)
