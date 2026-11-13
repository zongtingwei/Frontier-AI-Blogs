# Contextual Retrieval Appendix II：实验结果完整细分附录

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/24d4a563ebaa787ed82697d08642c0c216cdfc35e47e2c62aabc5926bc8b3a88.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

该报告是 Contextual Retrieval 附录 II，提供跨数据集、嵌入提供商、top-k 取值（5/10/20）、是否叠加 BM25、是否使用上下文检索与重排序（reranking）的完整实验结果细分，以 1 减 recall@20/@10/@5 及 NDCG 两类指标呈现。报告还附上评测集的示例问题与答案，覆盖代码库（如 Log4cxx 的 BasicConfigurator 默认布局）、模糊提问的代码库、小说情节（Sherlock 同人中神秘人物 MH 的签名）、数学论文（White 关于闭双曲 3-流形单射半径与基本群秩的定理）和 arXiv 论文（Penn Treebank 聚类算法实验，每个噪声水平 σ ∈ {0.05, 0.1, 0.15, 0.2} 用 20 个模型共 80 个模型）等类型。每个示例包含查询、标准答案、golden chunk 及用于上下文检索的上下文说明，展示不同领域检索任务的难度差异。

### 用途

可用于了解 Contextual Retrieval 评测的具体数据集构成、指标口径（1 减 recall@k 与 NDCG）和各领域的评测样本形式，便于复现或对比检索实验设计，以及参考代码、小说、论文等不同语料的 golden chunk 与上下文标注方式。

### 证据与限制

报告仅为实验结果表格与示例附录，正文未包含具体数值结论，需查阅原 PDF 中的图表数据；结果基于其评测集与当时的嵌入提供商配置，不同数据集与 top-k 设置下的表现不同，不能直接外推到其他语料或系统。

[原文](https://www-cdn.anthropic.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf)
