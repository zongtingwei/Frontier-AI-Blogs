---
article_id: 0534e827150ea3ca970e
source_content_hash: 29a0e2cc3198651129f51bebe12f9d80b1e3dfc64a2ab22f06f154525e9a84fe
generated_at: '2026-11-16T15:50:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 29a0e2cc3198651129f5
source_anchor: Trained on organism-wide human and mouse single-cell atlases and bulk
  functional genomics data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:50:10+00:00'
  source_content_hash: 29a0e2cc3198651129f51bebe12f9d80b1e3dfc64a2ab22f06f154525e9a84fe
  reading_scope: full_text
---

# AlphaGenome 2 技术报告：跨细胞状态的调控活性与变异效应预测

本报告介绍 Google DeepMind 的条件化序列到功能模型 AlphaGenome 2（AG2），输入 1-Mb 人类或小鼠 DNA 序列及目标条件（组织、细胞系、细胞类型或细胞状态）与物种标识，预测 RNA 覆盖、CAGE、剪接、染色质可及性、组蛋白修饰、转录因子结合、CpG 甲基化、接触图谱及基因表达等多模态输出。模型通过 FiLM 层从网络早期阶段注入条件嵌入，并经预训练、条件精炼、蒸馏与后训练四阶段训练，新增约 3977 条单细胞 scRNA-seq 与 scATAC-seq 假批量轨道（36 项研究）、185 个人类条件的细胞类型分辨甲基化数据，并在超过 1.07 亿人类单细胞表达谱上后训练。评测显示：GTEx 组织表达预测中位 Pearson r=0.71（AG1 为 0.61）；GTEx eQTL 因果判定在 90% 精确率下召回率从 17% 提升至 26%；TenK10K 单细胞 sc-eQTL 因果召回从 16% 提至 30%、符号预测从 23% 提至 43%；增强子-基因连接在 ENCODE-rE2G 基准达 AUPRC 0.78（AG1 为 0.73）。表达条件化使模型无需微调即可泛化到未见数据集，在帕金森病脑队列 caQTL 符号预测上超过在该队列数据上训练的 CREsted（AUC 0.892 vs 0.850）。报告同时发布了 640 条件下的增强子-基因连接图谱与约 700 万变异在 510 条件下的效应评分资源。

**阅读价值：**适合基因组学研究者了解条件化序列模型的设计细节（FiLM 条件化、蒸馏、单细胞表达自编码器后训练）与训练语料构成；报告的增强子-基因连接图谱与 GWAS 变异效应评分可直接用于复杂性状位点变异、靶基因与相关细胞类型的计算机注释；GTEx、TenK10K、IBDverse 等基准的评测设计（因果/符号/效应量三任务、距离与峰内分层）可复用于同类模型评估。

**证据与限制：**所有结果均为报告自报的计算预测与基准评测，未包含新的湿实验验证；AG2 在 90% 精确率下仅能召回少数精细定位 eQTL，对可及染色质之外、极远端或转录后机制的变异效应可能低估；瞬时、刺激与疾病状态覆盖不足，神经元亚群等精细状态区分仍困难；条件嵌入来自观察性稳态数据，报告明确指出模型能否预测基因敲除、过表达或动态状态转变的调控反应尚不清楚；官方声明该模型及其输出未经临床或诊断用途验证。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/alphagenome-2.pdf)
