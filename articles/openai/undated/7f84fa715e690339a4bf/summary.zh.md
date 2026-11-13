---
article_id: 7f84fa715e690339a4bf
source_content_hash: 03c777ce5d2a98ec5d2cdfcfd17ed52f20536497383f17f726f69aa3cb3070ea
generated_at: '2026-11-13T15:47:57+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 03c777ce5d2a98ec5d2c
source_anchor: In this section, we describe a new first-order gradient-based meta-learning
  algorithm called Reptile.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:57+00:00'
  source_content_hash: 03c777ce5d2a98ec5d2cdfcfd17ed52f20536497383f17f726f69aa3cb3070ea
---

# 一阶元学习算法报告：Reptile的方法、理论与少样本评估

报告研究如何仅用一阶导数学得可快速适应新任务的网络初始化，提出Reptile：反复抽取任务，在任务内进行多步SGD或Adam更新，再将初始化向更新后的权重移动，无需像FOMAML那样为每个任务显式划分训练与测试数据；单步更新等价于联合训练，多步更新则产生不同的学习效果。泰勒展开表明，Reptile、FOMAML与MAML的更新都包含降低平均损失及促进同一任务不同小批次梯度对齐的项，后者解释任务内泛化，但近似要求步长与更新次数的乘积足够小，另一种接近各任务最优解集合的解释仅属非正式论证。实验涵盖正弦回归、Omniglot和Mini-ImageNet，Reptile在Mini-ImageNet传导式五分类的一样本、五样本准确率分别为49.97%和65.99%，非传导式为47.07%和62.74%；报告同时发现测试时批归一化共享信息会提高成绩，FOMAML最终批次与此前批次重叠会明显损害表现，而强化学习尝试尚未取得正面结果。

**阅读价值：**提供实现简单的一阶元学习基线，并用梯度对齐解释多步任务内训练的作用；可据此检查内循环批次划分、更新次数和测试时批归一化设置，避免把评估协议差异误认成算法优势。

**证据与限制：**主要证据来自两个少样本图像分类基准和玩具回归任务，不能推断广泛任务优势；部分MAML结果引用既有研究，Reptile实验采用三个随机种子。理论展开有小步长条件，最优解集合解释并非严格收敛证明，训练与测试误差仍有较大差距。

[原文](https://arxiv.org/pdf/1803.02999)
