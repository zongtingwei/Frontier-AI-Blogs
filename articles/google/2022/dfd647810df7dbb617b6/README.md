# PaLM-SayCan：结合语言理解与机器人技能规划任务

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-08-16

博客介绍 PaLM-SayCan 将 PaLM 的语言理解与机器人可执行技能结合，通过交叉评估候选行动，把开放式指令拆解为可完成的步骤。官方报告，相比能力较弱的基线模型，接入 PaLM 后规划成功率提高14%、执行成功率提高13%，涉及至少八步的长程任务规划提升26%。系统还利用思维链解释指令，并通过安全指令约束、力限制、算法防护及紧急停止等措施开展实验。

### 用途

为机器人任务规划提供方法参考：将语言模型提出的行动与实际技能可行性联合评估，并分别衡量规划和执行表现。

### 证据与限制

结果来自官方研究报告，文中未给出样本量或说明增幅是相对百分比还是百分点；当时主要展示办公室小厨房任务，仍有机械与智能难题，不能据此推断通用环境表现或安全保证。

[原文](https://blog.google/innovation-and-ai/products/making-robots-more-helpful-with-language)
