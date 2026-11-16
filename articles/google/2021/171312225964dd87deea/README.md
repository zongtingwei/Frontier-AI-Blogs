# Enformer用Transformer预测DNA序列的基因表达

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-10-04

博客介绍Enformer以Transformer自注意力整合20万碱基对DNA输入，远程相互作用处理距离为此前方法的5倍以上；贡献分数显示模型可关注距基因逾5万碱基对的增强子，并学习绝缘子元件。官方报告其在自然与合成变异对基因表达影响的预测上更准确，并以NLRC5变异rs11644125提出SP1结合受扰导致低表达的机制假设；模型与初始常见变异预测当时已开放。

### 用途

可用于分析非编码区变异、辅助解读全基因组关联研究结果，并为增强子—基因调控及变异机制筛选可进一步实验检验的假设。

### 证据与限制

证据来自模型预测、贡献分数和既有方法比较，并非湿实验或临床验证；增强子贡献分数仅称与专门方法相当，NLRC5机制仍属计算假设，不能据此确认疾病因果或疗效。

[原文](https://deepmind.google/blog/predicting-gene-expression-with-ai)
