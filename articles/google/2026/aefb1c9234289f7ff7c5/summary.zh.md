---
article_id: aefb1c9234289f7ff7c5
source_content_hash: 85b8faef92818dc35dbad0e9fd326f1d2b368408510a196337616366987369f1
generated_at: '2026-12-22T05:57:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 85b8faef92818dc35dba
source_anchor: Trained on more than 564 million cell states, CellGemma predicts how
  cells react across four major types of biological interventions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:26+00:00'
  source_content_hash: 85b8faef92818dc35dbad0e9fd326f1d2b368408510a196337616366987369f1
  reading_scope: full_text
---

# CellGemma：预测细胞对候选治疗反应的开源基础模型

Google DeepMind 介绍 CellGemma，一个基于 Gemma 4 E4B 架构的开源基础模型，用于预测人类细胞对小分子药物、细胞因子、CRISPR 扰动及真实患者治疗数据的反应。模型在超过 5.64 亿个细胞状态上训练，用近 2 万个整基因专用 token 表示“细胞句子”，并只输出相对平均反应发生上调或下调的基因。体积为去年 27B 模型的六分之一，可在单张现代工作站 GPU 上本地运行，官方称在全部 32 项基准评测中是研究中唯一超过群体平均水平的模型。与学术伙伴合作，模型通过约 2 万基因全基因组筛选与 1.5 万药物化学筛选、超过百万次虚拟模拟，找到可提高肿瘤细胞 GPNMB 表达的候选药物；在 GPNMB 低表达或不表达的甲状腺癌细胞系中，部分药物确实提升了 GPNMB 蛋白表达，经这些药物预处理后与人 GPNMB CAR T 细胞共培养可清除肿瘤细胞，而单用 CAR T 不能。模型以 Apache 2.0 许可发布。

**阅读价值：**研究者可了解该模型如何用于虚拟筛选药物与基因靶点、预测基因扰动组合的相互作用并优先安排实验室验证；可从 Hugging Face、Google Colab 和 Google AI Studio 获取或试用模型，并通过官方表单表达合作意向。

**证据与限制：**CAR T 相关结果来自甲状腺癌细胞系共培养的实验室概念验证，尚未在临床验证；模型基准表现、信号提升幅度及药物增敏效果均为博客介绍，实际适用范围与疗效需独立验证。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma)
