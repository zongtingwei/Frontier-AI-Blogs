---
article_id: 7ca0509c4d193e0b1fef
source_content_hash: 129e180e0236a334c048e9aaad7ff4512bcbdd3953cd54d9e7bc6e2687b88508
generated_at: '2026-11-16T15:45:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 129e180e0236a334c048
source_anchor: Psychlab is a simulated psychology laboratory inside the first-person
  3D game world of DeepMind Lab
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:01+00:00'
  source_content_hash: 129e180e0236a334c048e9aaad7ff4512bcbdd3953cd54d9e7bc6e2687b88508
  reading_scope: full_text
---

# Psychlab技术报告：DeepMind Lab中的深度强化学习智能体心理学实验平台

报告介绍Psychlab，一个嵌入DeepMind Lab第一人称3D游戏世界中的模拟心理学实验室，可使经典心理物理学实验范式同时适用于人类与深度强化学习智能体。平台基于Lua的GUI脚本API构建任务，附带视觉搜索、变化检测、随机点运动辨别、多目标追踪、Glass图案检测、Landolt C视锐度测量等八种范例任务；人类被试结果复现了心理学文献中的经典效应，验证了实现的有效性。报告还以UNREAL智能体为对象开展视觉心理物理学研究：发现其在同等84×84分辨率下视锐度低于人类，且对较大目标学习更快（这与卷积权重共享的梯度求和有关），据此引入一个简单的中央凹视觉下采样模型，在全部八个DM-Lab laser tag任务上提升了UNREAL表现。UNREAL在运动辨别、变化检测和多目标追踪任务上均失败，表明其LSTM在跨时间整合信息方面能力有限。

**阅读价值：**可用于了解如何在3D RL环境中搭建人类与智能体可直接比较的行为实验平台；报告中的自适应阶梯程序、心理测量曲线方法及中央凹视觉预处理思路，可迁移到智能体视觉能力诊断与输入表示设计中。

**证据与限制：**结论基于UNREAL这一单一智能体和当时版本的DM-Lab/Psychlab代码库，实验所用平台与随后开源版本存在差异；人类数据仅来自一名专家被试（兼作者）的被试内设计；UNREAL在视觉搜索上反应时模式与人类不同等结果不必然推广到其他智能体架构；中央凹模型仅是视网膜采样的粗略近似。

[原文](https://arxiv.org/pdf/1801.08116)
