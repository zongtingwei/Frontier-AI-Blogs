---
article_id: 4a3dfad91f75e22c371f
source_content_hash: 62bd9667760d890fa14940dea131c9506b003580799df89b1647a7ae0a1ba29d
generated_at: '2026-11-13T15:44:45+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 62bd9667760d890fa149
source_anchor: We explore methods for option discovery based on variational inference
  and make
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:45+00:00'
  source_content_hash: 62bd9667760d890fa14940dea131c9506b003580799df89b1647a7ae0a1ba29d
---

# 变分技能发现：VALOR、课程学习与下游迁移评估

报告将变分技能发现与变分自编码器联系起来，提出VALOR：策略把随机上下文编码为行为轨迹，双向LSTM解码器依据轨迹中11个等间隔观测之间的状态变化恢复上下文，不读取动作，以鼓励可区分的动态行为；同时引入课程学习，在解码表现达到阈值后逐步增加上下文数量。研究以统一的普通策略梯度实现比较VALOR、VIC和DIAYN，通过位移、旋转与轨迹观察评估模拟机器人行为，核心比较采用三个随机种子；上下文嵌入和课程学习通常加快并稳定训练，三种方法的运动表现总体接近，点质量环境可学到数百种解码器可区分的模式，但课程学习未持续扩大行为多样性。机械手能产生部分自然动作，高维人形机器人却未发现自然步态；Ant-Maze实验冻结一次表现较好的VALOR预训练策略作为底层，其效果优于固定随机网络，却与从头训练的层级策略及非层级策略相近，未证明预训练技能带来下游性能优势。

**阅读价值：**可为无任务奖励的技能预训练提供轨迹解码、上下文嵌入和逐步扩展技能数量的设计参考，并帮助区分训练稳定性、解码可分性、行为多样性与下游任务收益四类评价目标。

**证据与限制：**证据来自模拟环境，行为评价部分依赖主观观察；VIC和DIAYN使用了不同于原始工作的实现，Ant还加入跌倒惩罚。更多可区分模式可能只是已有行为的细分，下游实验仅采用一次挑选出的预训练策略，不能据此推断普遍迁移收益。

[原文](https://arxiv.org/pdf/1807.10299)
