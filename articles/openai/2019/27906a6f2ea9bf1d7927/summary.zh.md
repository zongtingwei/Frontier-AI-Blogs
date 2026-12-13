---
article_id: 27906a6f2ea9bf1d7927
source_content_hash: 205d33efae5990407be754108e89e13e1e016237aaa076cc4a29b52dbd758bf0
generated_at: '2026-12-13T13:05:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 205d33efae5990407be7
source_anchor: as we increase model size, performance first gets worse and then gets
  better
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:15+00:00'
  source_content_hash: 205d33efae5990407be754108e89e13e1e016237aaa076cc4a29b52dbd758bf0
  reading_scope: full_text
---

# Deep Double Descent：更大模型和更多数据何时反而有害的技术报告

报告系统研究深度学习中的“双下降”现象：随模型规模增大，测试误差先升高后下降；在 CIFAR-10/100、IWSLT‘14、WMT’14 等数据集上，用 ResNet18、5 层 CNN 和 Transformer 验证了模型规模、训练轮数和样本量三个维度上的双下降。报告提出“有效模型复杂度”（EMC，即训练流程能拟合到近零训练误差的最大样本数）统一解释这些现象：当 EMC 与样本数接近（临界参数化区间）时测试误差出现峰值，而样本量增加会使峰值右移，导致某些设置下增加 4.5 倍样本反而恶化测试性能。实验涵盖 SGD、Adam 等优化器、数据增强与不同标签噪声比例；双下降在有标签噪声时最明显，但在无噪声设置（如 CIFAR-100 上的 ResNet、CNN 和 IWSLT'14 Transformer）也会出现测试误差峰。报告还指出训练足够久可纠正过拟合，最优早停可消除多数双下降现象，并给出集成在临界区间最有帮助的观察。

**阅读价值：**帮助机器学习实践者理解模型规模、训练时长与数据量之间的非单调关系：在临界参数化区间附近小幅改模型或训练流程可能意外损害测试性能；实践中可据此判断早停并非总是最优（测试误差可能再次下降），并在临界区间优先考虑集成。也可作为理解“更多数据一定更好”这一经验何时失效的实证参考。

**证据与限制：**结论为实验性证据和假设（广义双下降假设），作者未给出“充分小于/大于”临界区间的形式化定义，ε=0.1 为启发式选择，临界区间宽度依赖分布与训练流程且机制尚不完全清楚。实验限于所测数据集（CIFAR、IWSLT'14、WMT'14）、架构（CNN、ResNet18、Transformer）与优化设置；“更多数据有害”主要在训练到完成（无最优早停）时出现，作者未观察到最优早停下更多数据有害的情形。对深网络双下降的机制仅给出直觉解释，理论上仅在线性模型中成立。

[原文](https://arxiv.org/pdf/1912.02292)
