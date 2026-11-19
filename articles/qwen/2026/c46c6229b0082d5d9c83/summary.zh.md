---
article_id: c46c6229b0082d5d9c83
source_content_hash: 2976559c3ce53db72bb963b0f4259472f6c370e45e6cdcd8b01014689f619fc5
generated_at: '2026-11-19T05:31:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2976559c3ce53db72bb9
source_anchor: 'On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency,'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:59+00:00'
  source_content_hash: 2976559c3ce53db72bb963b0f4259472f6c370e45e6cdcd8b01014689f619fc5
  reading_scope: full_text
---

# Qwen3.8-Flash-Next 架构技术报告：评测、效率与训练稳定性

报告介绍 Qwen3.8-Flash-Next 的架构设计与消融实验。该模型为稀疏 MoE，总参数 125B，每 token 激活 6B，另有 51B n-gram 嵌入表存于主机内存。核心组件包括：GDN 与全局注意力按层混合（每四层一个全注意力层，CPT 阶段替换为压缩索引器的 Qwen Sparse Attention）、四分支加逐元素门的 Gated Residual（GR）、以及位于第 2 层的 n-gram 嵌入层。在 14 个预训练基准上，基础模型在 8 项上超过 397B-A17B 前代，其余落后不超过 2.6 分，而激活参数约为前代 1/3、训练 token 约 1/3、训练 FLOPs 约 1/9。优化上采用 Muon（NS 迭代 8 步）搭配 AdamW 分工，并重新拟合超参缩放律，预测更大批量与学习率；压力测试显示 GR 是稳定性的关键贡献者，4 倍最优学习率下 Muon+GR 零 loss 尖峰，全规模训练未依赖 qk-clip 等显式激活控制。报告还指出 loss 与下游准确率并不总是同向变化，如 n-gram 词表扩大单调降 loss 但下游收益饱和。

**阅读价值：**适合需要设计大规模稀疏 MoE 的工程团队参考：提供 GDN 混合注意力、QSA 稀疏索引器（token 预算 K=2048、压缩比 r=4）、GR 残差设计的具体配置与消融数据；其沿 loss/下游、训练-推理成本、稳定性三轴联合评估每个改动的决策方法，以及 1M 上下文下 QSA 预填 7.6×、解码 4.9× 的内核级加速数据和 noPE、稀疏写等被否决的案例，可直接用于架构选型与训练配置。

**证据与限制：**所有结果均为 Qwen 团队自报的预训练基准与自建评测流程，属于模型训练与推理效率范畴，不涉及湿实验或临床结果；多数消融在 25B-A3B 至 156B-A7B 等中等规模进行，外推至更大规模依赖其压力测试与缩放律验证；部分基准差异很小，报告自认可能落在评测噪声内；n-gram 嵌入的中文基准收益更一致，其他任务收益会饱和或波动。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen3.8-Flash-Next/main/tech_report.pdf)
