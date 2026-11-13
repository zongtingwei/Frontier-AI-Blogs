---
article_id: 881e2c9b2b45b7a47b65
source_content_hash: afaf914e90bc6d6df94688d22e191f4f1e7d4d1a4ba5cf878ffde41986c7d455
generated_at: '2026-11-13T15:44:45+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: afaf914e90bc6d6df946
source_anchor: 'We propose a practical method for L0 norm regularization for neural
  networks:'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:45+00:00'
  source_content_hash: afaf914e90bc6d6df94688d22e191f4f1e7d4d1a4ba5cf878ffde41986c7d455
---

# 通过L0正则化在训练中学习稀疏神经网络

报告提出可用随机梯度优化的L0正则化方法，以非负随机门控制权重是否参与计算，把非零参数数量的惩罚写为门开启概率之和，并将binary concrete分布拉伸后经过hard-sigmoid形成hard concrete分布，使门能精确取零或一，同时保留可重参数化的连续部分。门分布参数与网络权重共同训练，多个权重共享门即可形成神经元或卷积特征图级稀疏，方法还支持结合L2正则化；MNIST实验中，LeNet在一种设置下压缩为20-25-45-462的结构，测试错误率为0.9%，按层调整惩罚后结构为9-18-65-25，错误率为1.0%。在CIFAR实验中，采用较小惩罚系数的WRN-28-10训练200轮后，五次运行的测试错误率中位数分别为3.83%和18.75%，略低于引用的dropout基线3.89%和18.85%；增大惩罚会提高稀疏程度但略增错误率，报告以预期浮点运算量下降展示计算节省潜力，并未提供实际训练耗时加速的测量结果。

**阅读价值：**可作为训练期间联合学习网络结构与权重的方法参考，尤其适用于神经元和通道级剪枝；按层调整惩罚的实验还说明，减少参数存储与减少计算量需要分别衡量。

**证据与限制：**验证集中于MNIST、CIFAR及所选网络，不能直接推广到其他架构或任务。优化的是原始离散问题的替代目标；CIFAR基线来自既有文献，小幅误差改善未给出显著性结论，预期FLOPs减少也不等于硬件上的实际加速。

[原文](https://arxiv.org/pdf/1712.01312)
