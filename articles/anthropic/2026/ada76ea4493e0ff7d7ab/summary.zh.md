---
article_id: ada76ea4493e0ff7d7ab
source_content_hash: b10ac4773976843c2950fc8c9d72567da898d8b7a846de86efc05e99bb47737b
generated_at: '2026-12-13T13:04:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b10ac4773976843c2950
source_anchor: Three Concrete Challenges and Two Hopes for the Safety of Unsupervised
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:04:59+00:00'
  source_content_hash: b10ac4773976843c2950fc8c9d72567da898d8b7a846de86efc05e99bb47737b
  reading_scope: full_text
---

# 无监督引导安全的三大挑战与两个希望：压力测试报告

该报告系统评估无监督引导（UE，如 CCS、PCA 探针、ICM 式方法）与易到难泛化（E2H）在更接近真实场景的数据集上的可靠性。作者构造三类压力测试数据集：含有比真实性更显著的非真实特征（谄媚、标点、时态、政治立场、毒性等）的 GSM8K、LIAR、Civil Comments；训练集类别严重不平衡的 GSM8K 和 Ctrl-Z 恶意 bash 命令检测（安全样本比例 50%/99%/100%）；以及混合 GSM8K 数学题与规范性政治声明的“不可能任务”数据集。实验用 Llama 3.1 8B 与 70B，不含思维链。结果显示：注入谄媚特征时多数方法准确率下降超过 10 个百分点；99%/100% 安全样本的训练集下除 E2H 外所有方法 AUROC 不超过 0.75；所有 UE/E2H 方法对规范性政治声明的相对置信度低于 60%，即对超出能力的问题过度自信。报告还测试两个改进方向——多预测器集成、UE 与 E2H 组合——它们仅部分缓解性能退化，未可靠解决任一挑战。

**阅读价值：**可用于了解无监督引导方法在类别不平衡、显著伪特征和无法回答的问题等真实条件下会失效的具体模式；报告提供的数据集与代码（GitHub 开源）可作为设计和评测新 UE/E2H 方法的压力测试基准，帮助避免仅在理想化数据集上产生的过于乐观的评测结论。

**证据与限制：**报告自述所覆盖的 UE 和 E2H 方法具有代表性但不全面，未测试基于 SFT 或弱到强泛化的方法；部分数据集（如混合 GSM8K 与政治声明）构造不够真实，分布偏移导致部分方法按数据来源区分样本；结论基于 Llama 3.1 8B/70B 及特定构造数据集，不必然推广到其他模型或真实部署场景；集成与组合方法仅部分缓解问题，不能视为解决方案。

[原文](https://arxiv.org/pdf/2602.20400)
