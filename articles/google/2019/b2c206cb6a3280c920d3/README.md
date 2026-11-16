# Pythia：用深度学习修复古希腊铭文缺失文字

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-10-15

博客介绍Pythia，首个用深度神经网络从受损输入文本恢复缺失字符的古文本修复模型，处理公元前7世纪至公元5世纪的希腊字母铭文，能在字符与词两级工作并给出多个候选修复及置信度。在由最大古希腊铭文数字语料PHI转换成的PHI-ML数据集上，Pythia字符错误率为30.1%，而参与评测的牛津博士生为57.3%；73.5%的情况下正确序列出现在Top-20候选中。

### 用途

为铭文学等古文本研究者提供按置信度排序的候选修复辅助工具，代码与PHI-ML处理流程已开源，可复用于其他古代或现代语言。

### 证据与限制

评测对象为牛津博士生而非资深铭文学家；模型输出为假设候选，需由历史学者审核，不能替代专家判断。

[原文](https://deepmind.google/blog/restoring-ancient-text-using-deep-learning-a-case-study-on-greek-epigraphy)
