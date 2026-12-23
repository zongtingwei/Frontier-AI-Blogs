# CriticGPT：用基于GPT-4的批评模型辅助发现ChatGPT代码错误

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-27

博客介绍基于GPT-4训练的CriticGPT，用于对ChatGPT的代码输出写批评意见，帮助RLHF人类训练员发现错误。训练方法是让训练员向ChatGPT代码中手动插入错误并撰写示范批评，再用RLHF训练模型。实验中人类+CriticGPT的批评在超过60%的情况下被第二名训练员更偏好；在自然出现的错误上，CriticGPT的批评在63%的案例中优于ChatGPT的批评。

### 用途

了解如何用批评模型辅助人类审查AI输出，可参考其训练数据构造方式（人工插入错误并撰写示范批评）以及用测试时搜索在幻觉与检出错误数量之间调节精度-召回权衡的做法，对设计RLHF标注辅助工具有参考价值。

### 证据与限制

模型当时仅在ChatGPT的较短回答上训练，尚未覆盖长且复杂的任务；CriticGPT仍会幻觉出错误，训练员也可能因此误标注；研究聚焦可单点指出的错误，未处理分散在多处的错误；极复杂任务即使专家借助模型也未必能正确评估。

[原文](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)
