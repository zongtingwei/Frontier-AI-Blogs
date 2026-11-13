# 借助大型模型进行程序进化

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-06-17

研究提出 Evolution through Large Models（ELM），利用代码语言模型生成类似人类修改的程序变异，以改进遗传编程。主要实验将 ELM 与 MAP-Elites 结合，在原模型预训练未见过的 Sodarace 领域生成数十万个可运行、能产生行走机器人的 Python 程序，再用这些样本启动条件语言模型训练，使其根据地形输出合适的行走机器人。

### 用途

为缺少目标领域训练数据时，结合程序搜索、自动生成样本和条件模型训练提供研究参考。

### 证据与限制

所给摘要的主要证据来自 Sodarace 领域，未提供详细成功率或跨领域评测；不能据此推断已验证实体机器人部署能力。

[原文](https://openai.com/index/evolution-through-large-models)
