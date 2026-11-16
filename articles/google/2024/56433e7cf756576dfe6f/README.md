# 什么是长上下文窗口：Gemini 1.5 Pro 的容量与应用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-02-16

博客介绍，上下文窗口衡量模型一次可处理的 token 数量，扩大窗口可容纳更多文本、图像、音频、代码和视频。Gemini 此前支持 3.2 万 token，1.5 Pro 当时标准窗口为 12.8 万，向有限开发者和企业客户私密预览百万 token 窗口；官方另报告内部研究测试达到千万 token。团队展示了整库代码文档生成、45 分钟电影问答，以及提供语法手册和例句后的 Kalamang 翻译案例。

### 用途

可用于理解上下文容量与输入规模的关系，并为长文档摘要、整库代码分析、视频问答及依赖提示内参考资料的翻译任务设计提供参考。

### 证据与限制

案例来自官方团队介绍，文中未提供系统评测数据；Kalamang 翻译依赖输入的语法手册和例句，不代表模型原本掌握该语言。百万 token 当时仅限私密预览，计算开销大、延迟仍待优化；千万 token 属于内部研究测试，不是已发布的产品能力。

[原文](https://blog.google/innovation-and-ai/products/long-context-window-ai-models)
