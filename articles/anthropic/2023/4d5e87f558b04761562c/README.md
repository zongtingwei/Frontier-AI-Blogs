# 大型语言模型的道德自我纠正能力

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-02-15

研究摘要检验了经过人类反馈强化学习的语言模型，能否在收到指令后避免产生有害输出，并称三组实验支持这种道德自我纠正能力。作者报告该能力在 220 亿参数规模出现，通常随模型规模及 RLHF 训练增加而增强，并推测其依赖指令遵循能力及对刻板印象、偏见和歧视等规范概念的学习。

### 用途

为通过明确行为指令减少特定有害输出提供研究参考，也提示评估模型规模和后训练对指令效果的影响。

### 证据与限制

仅有摘要，缺少实验细节和效果数值；220 亿参数是所研究模型中的观察，不能视为通用阈值，也不能证明模型具有人类道德理解或普遍安全性。

[原文](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models)
