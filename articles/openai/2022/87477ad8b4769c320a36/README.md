# InstructGPT：用RLHF使语言模型更好遵循指令

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-01-27

博客介绍OpenAI通过人类反馈强化学习（RLHF）训练InstructGPT：先收集人类示范与输出排序数据，训练奖励模型，再用PPO微调GPT-3。当时该模型已成为API默认模型，1.3B参数的InstructGPT输出被标注者偏好程度超过175B参数的GPT-3，同时减少编造事实与毒性输出，并在微调中混入部分预训练数据以降低“对齐税”。

### 用途

了解RLHF三步训练流程（示范、奖励模型、PPO微调）的具体做法，以及用人类偏好评估对齐效果、缓解对齐税的实用方法，适合研究对齐技术工程实现时参考。

### 证据与限制

评测主要基于OpenAI自有标注者偏好及TruthfulQA、RealToxicityPrompts等公开基准，博客自述模型仍会生成有毒、有偏见或虚构内容；对齐仅反映标注者与研究团队偏好，不保证覆盖更广泛人群，且未验证非英语场景。

[原文](https://openai.com/index/instruction-following)
