# 用 Audio Understanding 评测与调优 GPT-Live 语音对话

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-11

博客介绍用 Audio Understanding 分析 GPT-Live 录音，找出转录文本无法发现的问题，如人名发音错误、口音不符和方言漂移。官方展示了三个案例：加会话提示纠正 Lakshmi 的印地语发音；用 Codex 自动化循环改写语音描述，将马德里口音适配评分从 1.3/5 提升到 5/5（自然度三者均 4/5）；生成多轮合成通话验证海湾阿拉伯语方言一致性，两次测试共十条回复全部达标。文中还给出评分维度、rubric 设计和与人类评分校准的方法。

### 用途

提供可复用的语音评测流程：定义可听判的评分标准、按评分量表对比语音、用盲测对比单次改动效果，以及给 Codex 设定目标和停止条件来自动化调优循环，适合语音助手开发者参考。

### 证据与限制

所有评分来自 Audio Understanding 的模型判断，且案例基于官方购物助手演示和合成通话，未涉及大规模用户实测或人类评测的系统对比结果；口音适配等分数仅反映示例录音上的表现。

[原文](https://developers.openai.com/blog/evaluating-gpt-live-with-audio-understanding)
