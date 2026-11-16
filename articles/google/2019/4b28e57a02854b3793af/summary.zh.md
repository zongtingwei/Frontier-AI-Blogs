---
article_id: 4b28e57a02854b3793af
source_content_hash: 62634e34b979df249ae92cd442f1fd06453b280b08a6308c14319a5b59ed4472
generated_at: '2026-11-16T11:11:52+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 62634e34b979df249ae9
source_anchor: PBT models were able to achieve higher precision by reducing false
  positives by 24%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:52+00:00'
  source_content_hash: 62634e34b979df249ae92cd442f1fd06453b280b08a6308c14319a5b59ed4472
  reading_scope: full_text
---

# 用进化选择训练自动驾驶神经网络

Waymo 与 DeepMind 将 Population Based Training（PBT）用于自动驾驶模型：多个网络定期竞争，较差者由继承较优网络完整状态、但超参数略有变异的后代替换，无须从头训练，并通过生态位和适应度共享维持多样性。在行人、骑行者和摩托车手区域提议网络实验中，PBT 在保持高召回率的同时较手工调参模型减少 24% 误报；其超参数方案以一半训练时间和资源超过 Waymo 先前网络，整体计算资源为随机并行搜索的一半。

**阅读价值：**为高召回约束下优化复杂指标、减少手工调参和设计自动超参数搜索提供可复用思路，也提示应使用独立验证集与评测集并频繁评估。

**证据与限制：**结果来自双方报告的特定感知网络实验，不能据此推断整车自动驾驶安全性或道路表现；频繁竞争当时需要每 15 分钟评估并借助数百台分布式机器，资源结论也不保证适用于其他任务。

[原文](https://deepmind.google/blog/how-evolutionary-selection-can-train-more-capable-self-driving-cars)
