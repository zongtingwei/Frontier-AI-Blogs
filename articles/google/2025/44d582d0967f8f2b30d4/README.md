# AlphaGenome：用于解读基因组调控变异的DNA序列模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-25

博客介绍AlphaGenome，一个DNA序列模型，输入最长100万个碱基对，预测数千种基因调控相关的分子性质，并可高效为变异打分。架构结合卷积层与transformer层，训练数据来自ENCODE、GTEx、4D Nucleome、FANTOM5等公共数据库。官方报告称在24项单序列预测评测中22项超过最佳外部模型，26项变异效应预测中24项持平或超过；2026年1月更新说明该研究已发表于Nature并开放代码。

### 用途

非商业研究者可通过AlphaGenome API对单个变异同时评估剪接、表达等多种调控效应，加速疾病机理假设生成；博客给出的T-ALL病例TAL1基因激活预测复现了已知疾病机制。

### 证据与限制

模型未针对个人基因组预测设计或验证，预测仅供研究用途、未用于临床；对超过10万碱基距离的远程调控元件捕捉仍是挑战；分子预测不能完整反映复杂性状或疾病的成因。

[原文](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome)
