# 绘制大语言模型的概念图谱

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-05-21

文章报告利用字典学习，从 Claude 3 Sonnet 中间层提取数百万个特征，覆盖实体、抽象概念及安全相关行为，其中部分可跨语言和图像响应。研究通过增强金门大桥、诈骗邮件和迎合等特征观察到对应输出变化，表明这些特征不仅与输入概念相关，也能因果性地影响实验中的模型行为。

### 用途

为理解神经元叠加表示、特征相似性和激活干预提供实例，并为监测危险行为及分析安全训练效果提供研究参考。

### 证据与限制

已发现特征仅覆盖部分概念，完整提取成本高昂，相关计算回路尚未厘清；存在危险内容特征不意味着模型通常会实施该行为，实际安全收益仍待验证。

[原文](https://www.anthropic.com/research/mapping-mind-language-model)
