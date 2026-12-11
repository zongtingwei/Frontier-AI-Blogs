# Learning to summarize with human feedback：用人类反馈强化学习训练文本摘要模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-09-04

OpenAI 博客介绍用 RLHF 训练英文摘要模型：先在 Reddit TL;DR 数据集上用监督学习微调 GPT 风格模型（主要为1.3B和6.7B参数），再用约6.5万条人类偏好比较训练奖励模型，最后用 PPO 结合 KL 惩罚做强化学习微调。结果显示1.3B 人类反馈模型胜过12B 纯监督模型，1.3B 和6.7B 模型的摘要在标注者偏好中超过原帖 TL;DR；在 CNN/DailyMail 新闻数据集上无需再微调即可迁移，6.7B 模型控制摘要长度后评分高于人工参考摘要。

### 用途

了解 RLHF 训练摘要模型的具体四步流程、数据质量管控做法（约80名签约标注者、入职培训与一致性监控），以及奖励模型过度优化会降低摘要质量的实验证据，可供研究人类反馈训练和奖励模型代理问题时参考。

### 证据与限制

评价基于 OpenAI 雇佣的标注者偏好和 1–7 分人工评分，非独立基准；控制长度后6.7B 偏好率从70%降至65%，说明部分收益来自更长摘要。模型在 7 分制评估中仅 45% 的情况下获得满分 overall，仍会生成不准确摘要；训练数据为审核较少的 Reddit 帖子，可能生成有偏见或冒犯性内容。RL 微调 6.7B 模型约需 320 GPU 天。博客为当时实验报告，不代表当前产品能力。

[原文](https://openai.com/index/learning-to-summarize-with-human-feedback)
