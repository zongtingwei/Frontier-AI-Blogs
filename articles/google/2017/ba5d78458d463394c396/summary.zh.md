---
article_id: ba5d78458d463394c396
source_content_hash: 75184fcf86b6017c255c9435784167ebd870301c8b25742f547d97d6bf08bec9
generated_at: '2026-11-16T15:45:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 75184fcf86b6017c255c
source_anchor: 'We tested RN-augmented networks on three tasks: visual question answering'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:24+00:00'
  source_content_hash: 75184fcf86b6017c255c9435784167ebd870301c8b25742f547d97d6bf08bec9
  reading_scope: full_text
---

# Relation Networks：用于关系推理的即插即用神经网络模块技术报告

报告提出 Relation Networks（RN），一种以对象集合为输入、对全部对象对计算关系函数 gθ 并聚合（求和）的即插即用神经网络模块，使关系推理能力内建于架构而无需显式学习。RN 与 CNN、LSTM 联合端到端训练时，可促使上游模块自发产生“类对象”表示。在 CLEVR 视觉问答（像素输入）上，CNN+LSTM+RN 模型达到 95.5% 的总体准确率，超过当时最佳通用视觉 QA 模型约 27 个百分点并超过人类 92.6% 的水平；从状态描述输入训练达 96.4%。在自建的 Sort-of-CLEVR 数据集上，CNN+RN 在关系与非关系问题上均超 94%，而 CNN+MLP 在关系问题上仅约 63%，说明标准卷积网络缺乏通用关系推理能力。在 bAbI 文本问答上联合训练通过 18/20 任务，在归纳任务上错误率仅 2.1%。在 MuJoCo 模拟的质点-弹簧系统上，连接推断和系统计数任务分别达 93% 与 95%，而参数量相当的 MLP 仅接近随机水平。

**阅读价值：**可了解 RN 模块的数学定义（对 i,j 求 gθ(oi,oj) 后由 fφ 聚合）、三种输入形态（CNN 特征图单元、状态描述矩阵、LSTM 句子嵌入）的完整架构与训练超参数细节，以及关系推理类任务上可复现的基准数字；附录还给出失败案例分析（遮挡严重、需高精度定位的场景）和 Sort-of-CLEVR 数据集的具体构成。

**证据与限制：**结果限于报告所测的合成基准（CLEVR、Sort-of-CLEVR、bAbI、模拟质点-弹簧系统），未涉及真实世界图像或开放域任务；RN 对 n 个对象需计算 n² 个对象对，报告承认存在二次复杂度问题，提出用注意力等机制裁剪但未在本报告中实现；CLEVR 上的 96.9% 对比模型使用了额外的功能程序监督信号，不能直接比较；动态系统任务基于模拟数据，向真实运动捕捉数据仅为初步迁移演示。

[原文](https://arxiv.org/pdf/1706.01427)
