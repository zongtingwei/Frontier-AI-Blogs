# OpenAI博客：用能量函数学习near、between等空间概念

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-11-07

博客介绍OpenAI开发的能量基模型，将概念表示为能量函数E(x,a,w)，其中x为世界状态、a为注意力掩码、w为概念条件向量，网络基于relational network架构构建，可同时执行概念的识别（修改注意力掩码）与生成（修改实体位置）。模型仅需5个演示即可学会near、above、between、closest等以二维点集表达的概念，并可将二维粒子环境中学到的概念迁移到三维物理机器人环境，无需在新环境重新训练。

### 用途

帮助读者了解能量函数建模概念的具体方法：概念满足时能量为零、不满足时能量高，以及单一网络同时支持生成与识别的训练流程，可参考用于少样本概念学习与跨域迁移任务的设计。

### 证据与限制

结果基于二维粒子环境与博客所述的三维机器人环境实验，概念类型限于视觉、空间、邻近和时间关系等简单情形；当时尚未与决策策略整合，也未探索更丰富的三维环境，博客明确这些属于下一步工作。

[原文](https://openai.com/index/learning-concepts-with-energy-functions)
