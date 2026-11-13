# 无监督学习得到的情感神经元

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-04-06

文章介绍了在8200万条 Amazon 评论上预测下一个字符的 mLSTM，其学得的表示中出现了高度预测情感的单个神经元，修改该神经元还可调节生成文本的情感。利用这些表示训练的线性分类器，在 Stanford Sentiment Treebank 上达到91.8%准确率，超过文中所列此前最佳的90.2%。官方还报告，匹配既有监督系统表现所需的标注样本可减少30至100倍。

### 用途

为研究语言预测目标如何产生可迁移表示、低标注量分类及可解释内部特征提供早期案例。

### 证据与限制

无监督的是表示预训练，最终分类器仍使用标注数据；长文档和偏离评论领域的文本表现较弱，向其他模态推广仅是研究设想。

[原文](https://openai.com/index/unsupervised-sentiment-neuron)
