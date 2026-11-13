---
article_id: 80bedfc9d0a860b1df83
source_content_hash: a5ffd92bc98a9d9d0e5ec6acc22406364510ff04d70cf1dc868e11bc2b6f1d79
generated_at: '2026-11-13T15:07:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a5ffd92bc98a9d9d0e5e
source_anchor: training SAEs on the mean hidden state across a token span rather than
  on individual token activations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:21+00:00'
  source_content_hash: a5ffd92bc98a9d9d0e5ec6acc22406364510ff04d70cf1dc868e11bc2b6f1d79
---

# Turn-Averaged SAEs：轮次平均稀疏自编码器用于特征发现与长上下文归因（技术报告）

报告提出 turn-averaged SAE：不再对单个 token 激活训练稀疏自编码器（SAE），而是对一段（如对话中的一个 Human/Assistant 轮次）的平均隐藏状态训练 SAE，训练目标仍是标准重构损失，架构无需改动。作者在 Qwen-2.5-7B-Instruct（d_model=3584）上、用 LMSYS-Chat-1M 数据训练（BatchTopK，d_sae=32,768，k=128），并对比两种混合架构：分离式（decoupled，两个独立 SAE 分别处理均值和残差）与嵌套式（nested，用 Matryoshka 式损失在单个 SAE 中联合训练轮次级与 token 级特征）。重构质量上，嵌套模型轮次级 nMSE 为 0.116，per-token nMSE（0.167）接近纯 per-token SAE（0.162）；对 per-token SAE 编码均值时误差高达 0.355，说明均值信号对其 off-distribution。定量评测（基于 Sonnet 4.6 判别，2000 个 holdout 轮次）显示两种排序相反：per-token max 池化特征在 10 轮匹配（判别力）上最优（95.0%），而 turn-averaged 特征在覆盖度上最优——两两比较平均胜率 87.9%、5 路排名平均名次 2.03、嵌入相似度 0.663（k=3）。归因图方面，turn-averaged 使节点从每 token 每层降至每轮每层（10 轮 250 token 的对话从约 128K 节点降至约 5K），并通过 36,000 次干预实验验证边权重（符号匹配各图平均约 100%，最低 95%）；嵌套模型在 completeness 和 replacement 充分性指标上得分最高，超过事后聚合的 per-token 特征。案例还展示了 14 轮对话中从拒绝退化为重复输出的可解释归因链，以及用对比提示挖掘与 evil、幻觉、谄媚等人格相关特征的无监督流程。

**阅读价值：**可用于理解如何在长上下文和多轮对话中做可解释性分析：turn-averaged SAE 提供了一种实现简单（无需改架构）、计算开销可控（约 1.5 小时、4×H100 训练一个 epoch）的方式，把分析单元从 token 升到轮次或任意跨度；嵌套 SAE 架构可供需要在单个模型中同时保留轮次级与 token 级特征的研究者参考；报告还给出了判别力与覆盖度两类评测方法、归因边权重公式及干预验证流程，均可复用为评估框架。

**证据与限制：**实验规模远小于生产环境：仅 7B 模型、SAE 宽度 32,768、训练数据为 LMSYS-Chat-1M，未在前沿模型或更宽 SAE 上验证。评测流程全程依赖 LLM（Claude 生成特征描述、结构化摘要与判断；判别模型对提示方式敏感，如 Sonnet 加 assistant prefill 时判别近乎随机），且 turn-averaged 与 per-token 的自动解释提示条件不完全一致，缺乏不依赖 LLM 的 ground-truth 基准。定性分析（特征发现、两个长文档、单个对话的归因子图）均为人工挑选的少量案例。干预相关性（Spearman/Pearson）随对话长度增加而下降，符合一阶近似的预期；嵌套模型 per-token 重构略差于纯 per-token SAE（0.167 对 0.162）。

[原文](https://arxiv.org/pdf/2606.28548)
