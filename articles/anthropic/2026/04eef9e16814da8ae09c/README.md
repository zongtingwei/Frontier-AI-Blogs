# 将开源对齐测试工具 Petri 移交独立机构

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-07

文章介绍 Petri 3.0 的更新，以及将其开发工作移交非营利 AI 评估机构 Meridian Labs，旨在增强工具独立性与结果可信度。Petri 由审计模型模拟场景，再由评判模型为目标模型的失准行为评分；新版拆分审计与目标组件，通过 Dish 使用真实系统提示和运行框架提升测试真实性，并整合 Bloom 深入评估特定行为。官方称，自 Claude Sonnet 4.5 起，Petri 已用于各代 Claude 的对齐评估。

### 用途

为需要搭建模型行为审计流程的团队提供参考，尤其适合结合广泛场景筛查与针对欺骗、迎合等行为的深入测试。

### 证据与限制

文章未提供新版准确率或误判率对比；提升场景真实性并不保证消除模型对测试的识别，模型自动评分也不等同于真实部署中的安全保证。

[原文](https://www.anthropic.com/research/donating-open-source-petri)
