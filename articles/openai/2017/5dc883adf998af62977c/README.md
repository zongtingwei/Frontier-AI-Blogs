# Unsupervised Sentiment Neuron：通过预测下一字符学出情感表征

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-04-06

博客介绍了一个无监督系统：在8200万条Amazon评论上训练4096单元的乘性LSTM，仅以预测下一字符为目标。在其单元上训练线性模型，在Stanford Sentiment Treebank达到91.8%准确率（此前最佳90.2%），且L1正则化模型仅需11个标注样本即可匹敌多通道CNN、232个样本匹敌CT-LSTM Ensembles。训练中发现单个"情感神经元"几乎承载全部情感信号，改写其数值可直接控制生成文本的情感。

### 用途

了解大规模下一步预测模型如何附带学出高质量无监督表征，以及在标注样本稀缺时用预训练表征加线性模型做情感分类的具体方法和数据效率对比。

### 证据与限制

结果基于Amazon评论语料训练的字符级模型；博客自述在长文档数据集上效果较弱，输入文本偏离评论类数据时表现下降。长文本记忆能力和更广领域的适用性在文中被列为待验证方向，其推理建议（如视频预测模型）属参考价值而非已验证结果。

[原文](https://openai.com/index/unsupervised-sentiment-neuron)
