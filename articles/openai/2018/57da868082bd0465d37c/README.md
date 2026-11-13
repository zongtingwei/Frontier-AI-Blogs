# 利用最优传输改进 GAN

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-03-15

摘要介绍 OT-GAN，通过最小化生成分布与数据分布之间的“小批量能量距离”训练生成模型。该距离结合原始形式的最优传输与对抗学习特征空间中的能量距离，提供无偏的小批量梯度；作者报告其在大批量训练时较稳定，并在若干图像生成基准上达到当时领先水平。

### 用途

为研究生成模型的分布距离、梯度估计和训练稳定性提供方法线索。

### 证据与限制

页面未列出具体数据集、评价指标或实验数值；稳定性结论明确关联大批量训练条件，不能据此推断小批量下表现或计算效率。

[原文](https://openai.com/index/improving-gans-using-optimal-transport)
