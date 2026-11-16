# Sparrow：基于人类反馈训练更安全的对话智能体

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-09-22

博客介绍DeepMind的研究模型Sparrow，一个可通过Google检索互联网证据来回答问题的对话智能体，用基于人类偏好反馈的强化学习训练，并设有“不要威胁性言论”“不得自称人类”等初始规则及独立的规则违反判定模型。据研究参与者评估，Sparrow在事实性问题上78%的情况给出合理且有证据支持的回答；对抗性探测下其违规率为8%，而原始基线对话模型的违规率约为其3倍。

### 用途

展示了用偏好反馈和规则模型约束对话智能体行为的训练机制，对研究安全对齐方法有参考价值。

### 证据与限制

Sparrow是研究性概念验证，仍会幻觉事实、离题或违规；规则集为初步版本，研究仅覆盖英语，其他语言和文化场景的结果尚未验证。

[原文](https://deepmind.google/blog/building-safer-dialogue-agents)
