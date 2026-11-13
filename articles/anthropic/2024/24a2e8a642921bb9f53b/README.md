# Claude 的性格：如何训练好奇、诚实与开放的行为倾向

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-08

文章介绍 Claude 3 首次在对齐微调中加入“性格训练”，目标是在避免伤害之外，培养好奇、开放、审慎和诚实等行为倾向，同时让用户理解模型的偏见与关系边界。训练采用 Constitutional AI 的变体，由 Claude 生成相关提问、候选回答并自行排序，再训练偏好模型；研究人员负责制定特征并检查行为变化。

### 用途

为设计助手的价值表达、反迎合行为及人机关系边界提供参考，也说明如何结合合成偏好数据与人工行为检查。

### 证据与限制

文章主要介绍设计理念与训练流程，未提供量化对照实验；用户认为对话更有趣的反馈，不能证明性格训练的独立效果，也不构成模型具有意识的证据。

[原文](https://www.anthropic.com/research/claude-character)
