---
article_id: 23d0852bdc284fcdaf7b
source_content_hash: 376501a472c79f5d6964b5018f599df7c6f65f58459c568798a61763ff38665f
generated_at: '2026-11-13T15:44:31+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 376501a472c79f5d6964
source_anchor: we construct an unbiased estimate of the log-density with O(D) cost,
  allowing completely
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:30+00:00'
  source_content_hash: 376501a472c79f5d6964b5018f599df7c6f65f58459c568798a61763ff38665f
---

# FFJORD：用连续动力学构建可扩展的可逆生成模型

报告提出 FFJORD，用神经网络定义常微分方程，将简单基础分布连续变换为数据分布；通过 Hutchinson 随机迹估计与向量—雅可比积，将迹计算开销降至随输入维度线性增长，并结合自适应数值积分和伴随法训练，减少对网络结构的限制，在单次求解中固定噪声以保持动力学确定性。评测覆盖五个表格数据集、MNIST、CIFAR10及四个变分自编码器任务：表格密度估计均优于所比较的可逆模型，但部分自回归模型更强；多尺度模型在两项图像任务上的负对数似然分别为0.99和3.40 bits/dim，Glow为1.05和3.35，报告称图像模型参数量不到Glow的2%，四项变分推断任务的负ELBO均值也最低。上述结果伴随计算代价：整体运行慢于竞争方法，求解器调用次数会随训练增长；除两项图像密度估计外，测试使用精确迹，图像测试仍用随机估计，因此理论上的无偏对数密度估计须与数值积分误差区分。

**阅读价值：**可用于理解连续归一化流如何兼顾密度计算与可逆采样，并为表格密度估计、图像生成及变分后验设计提供方法参考；瓶颈结构、多尺度结构和求解器容差实验有助于评估精度、参数量与计算时间的取舍。

**证据与限制：**证据来自报告所列数据集与比较方法，不能推断所有生成任务上的优势；低参数量不代表运行更快。通用求解器主要适用于可高效求解的非刚性动力学，过大的容差会引入训练偏差；瓶颈技巧只在部分噪声设置下加快收敛。

[原文](https://arxiv.org/pdf/1810.01367)
