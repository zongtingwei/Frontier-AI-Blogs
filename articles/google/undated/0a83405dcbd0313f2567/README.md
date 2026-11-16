# AlphaGenome Atlas：全基因组硅饱和突变预测非编码变异影响的技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/07011853872613cb7bd3ce8ca62cd2621ad50b0a16e6f5dec3e480b3d190af2c.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍 AlphaGenome Atlas，利用 AlphaGenome 模型对 hg38 全部约 90 亿个单核苷酸变异及来自 gnomAD、UK Biobank、All of Us 的逾 1 亿个观测 indels 进行硅饱和突变预测，覆盖剪接、染色质可及性、转录因子结合、组蛋白修饰、RNA-seq 等 12 类分子表型，每个变异平均约 2.7 万个标量预测。基于预计算分数训练 18 特征的 AlphaGenome Variant Impact（AVI）评分并给出 SHAP 特征归因，还用 TF-MoDISco/MotifCompendium/FiNeMo 从贡献分数中鉴定出 2,601 个基序及约 2,530 亿个基序实例。AVI 在 ClinVar 内含子（AUPRC 0.76 对 GPN-Star-V 0.44）、同义（0.57 对 CADD 0.35）、3'UTR（0.50 对 0.18）等基准优于对比方法；在 10 项饱和基因组编辑筛选中 8 项相关性最高。应用方面，AVI 协助解决一例癫痫性脑病罕见病（DNM1 内含子剪接变异，小基因实验 AUPRC 0.943），并使 UK Biobank 2,028 种血浆蛋白的罕见非编码变异聚合关联发现率提升 22%。

### 用途

可供遗传学研究者通过 API 或在线界面查询全基因组预计算变异分数、AVI 评分及特征归因，用于非编码变异优先级排序、VUS 解释、罕见病候选变异筛查和稀有变异聚合关联分析的过滤；基序图谱可用于研究细胞类型特异性的顺式调控元件与转录因子功能分类。

### 证据与限制

报告明确说明 Atlas 与 AVI 仅是预测分子效应的研究工具，不能单独作为临床诊断证据；AlphaGenome 训练数据存在缺口（不覆盖非聚腺苷酸化非编码 RNA、细胞类型分布不均），不建模反式调控机制；基序图谱受模型预测保真度限制，其标签较为宽泛；UK Biobank 分析因 RAP 平台临时停机使用了稍早的内部版本 Atlas。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome/alphagenome-atlas.pdf)
