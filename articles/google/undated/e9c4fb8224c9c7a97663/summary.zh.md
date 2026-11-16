---
article_id: e9c4fb8224c9c7a97663
source_content_hash: 947ac10637d3ca0b674c4357150558e5f97258b890ed62f7a6cb2ffa7d351a9c
generated_at: '2026-11-16T15:47:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 947ac10637d3ca0b674c
source_anchor: takes as input 1 megabase of DNA sequence and predicts thousands of
  functional
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:28+00:00'
  source_content_hash: 947ac10637d3ca0b674c4357150558e5f97258b890ed62f7a6cb2ffa7d351a9c
  reading_scope: full_text
---

# AlphaGenome：基于统一DNA序列模型推进调控变异效应预测（技术报告）

该报告介绍Google DeepMind的AlphaGenome模型，该模型以1 Mb DNA序列（人类或小鼠）为输入，在11种模态（基因表达RNA-seq/CAGE/PRO-cap、剪接位点与位点使用、剪接连接、染色质可及性DNase/ATAC、组蛋白修饰、转录因子结合、染色质接触图）上预测数千条基因组轨道，人类5,930条、小鼠1,128条，最高达单碱基对分辨率。架构为U-Net式编码器-Transformer-解码器，约4.5亿参数，通过序列并行在8个TPUv3核心上训练1 Mb输入；训练分两阶段：基于Borzoi交叉验证fold的预训练，以及用64个all-folds教师模型蒸馏出单个学生模型用于变异效应预测（单次H100推理不足1秒）。评测方面，在24项基因组轨道预测任务中22项、26项变异效应预测任务中24项达到或超过最强外部模型，如相对Borzoi的eQTL符号预测auROC从0.75提升至0.80、细胞类型特异性基因表达LFC提升+17.4%，剪接连接评分在多数sQTL、GTEx剪接异常和ClinVar基准上优于Pangolin、DeltaSplice等。报告还通过消融验证了1 bp目标分辨率、1 Mb训练序列长度、蒸馏和多模态学习的贡献，并以TAL1癌基因变异为例展示跨模态变异机制复现。

**阅读价值：**帮助计算生物学与遗传学研究者了解统一序列到功能模型的设计（长序列+碱基对分辨率+多模态蒸馏），并可作为非编码变异功能注释、sQTL/eQTL/caQTL变异评分、剪接异常分析和增强子-基因关联研究的基准参考；报告提供了19种推荐变异评分配置、分位数校准方法和ISM贡献分数等技术细节，可用于复现或扩展变异效应分析流程。

**证据与限制：**报告自述的评测主要针对人类数据，物种覆盖仅限人类和小鼠；对超过100 kb的远端调控元件影响捕捉仍不足，组织特异性模式与条件特异性变异效应预测仍有挑战；未在个人基因组预测上做基准测试。模型预测的是分子层面后果，不能直接预测表型或疾病结局；MFASS剪接基准上未超过Pangolin（auPRC 0.51 vs 0.54），复杂性状GWAS变异优先级任务中CADD等整合保守性的方法仍更强。所有性能均为模型自报的基准结果，不等于临床验证。

[原文](https://storage.googleapis.com/deepmind-media/papers/alphagenome.pdf)
