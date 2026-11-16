---
article_id: c3ab01e47e614fe3cf33
source_content_hash: bf65d0286ac1718914ad9505918d3ccf5d0f9c97366eec8a4dfaf1018122d0cf
generated_at: '2026-11-16T15:47:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bf65d0286ac1718914ad
source_anchor: based solely on attention mechanisms, dispensing with recurrence and
  convolutions entirely. Experiments on two machine translation tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:39+00:00'
  source_content_hash: bf65d0286ac1718914ad9505918d3ccf5d0f9c97366eec8a4dfaf1018122d0cf
  reading_scope: full_text
---

# Attention Is All You Need：提出完全基于注意力的 Transformer 架构技术报告

报告提出 Transformer，首个完全依赖注意力机制、不使用循环或卷积的序列转换模型。架构采用 6 层编码器-解码器堆叠（d_model=512），核心为缩放点积注意力与多头注意力（8 头，每头 d_k=64），配合位置式前馈网络、正弦位置编码、残差连接与层归一化。在 WMT 2014 英德翻译上，big 模型（8 块 P100 GPU 训练 3.5 天）取得 28.4 BLEU，超过此前最佳结果（含集成模型）2 BLEU 以上；英法翻译取得 41.8 BLEU 的单模型最优成绩，训练成本远低于既有模型。消融实验显示多头数、d_k 大小、模型规模和 dropout 均影响质量，正弦位置编码与学习式位置嵌入结果几乎相同。模型还成功泛化到英文成分句法分析：4 层 Transformer 在 WSJ 仅监督设置下 F1 达 91.3，半监督达 92.7。

**阅读价值：**理解自注意力、多头注意力和位置编码的设计动机与实现细节；报告给出完整训练设置（数据规模、优化器 warmup 策略、正则化、推理超参数）和消融表，可用于复现基线或指导架构变体设计；第 4 节对自注意力与循环、卷积层的复杂度和路径长度对比可作为选型参考。

**证据与限制：**评测仅限机器翻译与英文成分句法分析，报告未涉及文本之外模态；BLEU 与训练成本为作者基于 GPU 估算的 FLOPs 自报数据；句法分析 F1 未超过部分生成式与多任务方法；表 3 的困惑度为按 word-piece 统计，不可与按词统计结果直接比较。

[原文](https://arxiv.org/pdf/1706.03762)
