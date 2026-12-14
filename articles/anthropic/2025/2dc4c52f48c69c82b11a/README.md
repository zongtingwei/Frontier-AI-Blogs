# Anthropic 博客介绍 Claude 处理自杀自伤话题与减少谄媚的安全措施

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-18

博客介绍 Anthropic Safeguards 团队在用户心理健康方面的措施：通过系统提示和强化学习训练 Claude 在自杀、自伤话题中以共情方式回应并引导用户寻求专业帮助；在 Claude.ai 上部署分类器，检测相关对话并显示由 ThroughLine 提供的、覆盖170多个国家的求助资源横幅。评测方面，官方报告 Opus 4.5 在高风险单轮请求中恰当回应率为98.6%，多轮场景为86%，旧对话续写压力测试中为91%；谄媚评测显示新模型表现显著优于 Opus 4.1，并开源了审计工具 Petri。博客还说明 Claude.ai 要求用户年满18岁。

### 用途

可了解 AI 产品在敏感心理对话上的训练方法、产品干预（分类器与求助资源横幅）与评测设计，包括单轮、多轮和 prefill 压力测试的具体做法与结果；Petri 为开源谄媚审计工具，可用于对比不同模型。

### 证据与限制

数据为 Anthropic 官方自报评测结果，评测使用合成提示或匿名真实对话，且部分评测在无系统提示下运行；prefill 测试衡量的是从旧模型对话中纠正的能力，不代表新对话的实际表现；官网自述措施与第三方验证结果不能等同。

[原文](https://www.anthropic.com/news/protecting-well-being-of-users)
