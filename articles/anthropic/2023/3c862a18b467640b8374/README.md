# 集体宪法AI：用约1000名美国公众意见对齐语言模型

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-17

Anthropic 与 Collective Intelligence Project 通过 Polis 平台让约1000名美国成年人投票并提交规则，共收集1127条陈述、38252票，据此整理出一份公众来源的宪法，并用 Constitutional AI 训练了 Public 与 Standard 两个 Claude Instant 规模的模型。评估显示两模型在 MMLU、GSM8K 上表现相当，helpfulness 和 harmlessness 的 Elo 分数无显著差异；Public 模型在 BBQ 的九个社会维度上偏见得分均更低，政治立场倾向与 Standard 模型相似。博客还详细披露了参与者筛选、陈述去重与改写、prompt 数据库选择等主观决策及经验教训。

### 用途

了解民主式公众输入如何转化为 AI 训练原则，以及该流程中大量未公开的主观判断；对设计公众参与式 AI 治理实验、CAI 训练实操（如 harmlessness 数据权重调整）有直接参考价值。

### 证据与限制

样本仅限约1000名美国成年人，具 AI 熟悉度筛选，不具全球代表性；仅在小模型上做初步实验，评估集有限；公众陈述到 CAI 原则的改写含主观编辑；BBQ 偏见差异较小，OpinionQA 显示两模型均偏向自由派受访者。

[原文](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input)
