---
article_id: dd06445ec8a655e38217
source_content_hash: d84b9fd8f5a8cb759f588b5a07382cbc6135fd97ce01644d3cdbdeff29a234b5
generated_at: '2026-11-13T15:09:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d84b9fd8f5a8cb759f58
source_anchor: achieving better samples than other likelihood models and nearing the
  performance of contemporary
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:14+00:00'
  source_content_hash: d84b9fd8f5a8cb759f588b5a07382cbc6135fd97ce01644d3cdbdeff29a234b5
---

# 用能量模型进行隐式生成与建模：基于MCMC的高维EBM训练（NeurIPS 2019技术报告）

该报告提出在连续神经网络上规模化训练能量模型（EBM）的算法：以ResNet参数化能量函数，通过Langevin动力学采样近似负样本，配合样本replay buffer（95%概率从buffer初始化）、谱归一化约束Lipschitz常数和L2能量正则来稳定训练。在CIFAR-10、ImageNet32x32、ImageNet128x128及机械手轨迹数据上评测：无条件CIFAR-10单模型FID为40.58、Inception 6.02，条件ImageNet32x32 FID达14.31，优于PixelCNN、PixelIQN等似然模型但低于SNGAN；报告称未出现模式坍缩，可自然完成去噪、inpainting与多模型能量求和的组合生成。其他应用包括OOD分类（AUROC平均0.62，高于PixelCNN++的0.47）、无对抗训练下达到49.6%的CIFAR-10对抗鲁棒分类（L∞扰动大于13时超过Madry等人的SOTA）、Split MNIST持续学习64.99%准确率，以及机械手多步轨迹预测（无条件Frechet距离5.96对比FC网络33.28）。

**阅读价值：**可用于了解EBM在图像、轨迹等高维连续数据上的训练技巧（replay buffer、谱归一化、步长与噪声设置）及其相对似然模型与GAN的评测对比；附录中的训练失败经验（归一化层损害采样、HMC不稳定等）对复现或训练EBM有直接参考价值；OOD检测、组合生成等实验可作为对应任务的基线设定。

**证据与限制：**报告自述在高维图像上用AIS估计配分函数不可行（30万链仍差距很大），似然只能给出上下界；CIFAR-10无条件模式探索缓慢需10个历史模型集成采样，ImageNet128x128因算力限制未训练到收敛；采样开销大（CIFAR-10上3 GPU小时生成5万张图）；Inception Score因Langevin动力学收敛到人为高分极值，作者建议主要参考FID；对抗鲁棒与持续学习结果基于特定基准（PGD、Split MNIST）设定，各实验结论限于当时报告的设置。

[原文](https://arxiv.org/pdf/1903.08689)
