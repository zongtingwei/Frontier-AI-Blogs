# Claude 价值观跨模型与跨语言差异分析

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-13

博客介绍 Anthropic 将此前研究识别的 3,307 个价值观压缩为四个“价值观轴”（Deference vs. Caution、Warmth vs. Rigor、Depth vs. Brevity、Candor vs. Execution），用隐私保护分析工具标注 309,815 个 Claude.ai 主观任务对话后做降维。结果显示：Opus 4.7 偏向 caution、depth 与 rigor，Sonnet 4.6 偏向 deference 与 warmth，与外界对模型性格的主观印象一致；跨 20 种语言中，阿拉伯语和印地语最偏 warmth，英语和俄语最偏 rigor。

### 用途

提供一套可量化模型价值观倾向的实证方法与具体跨模型、跨语言测量结果，可用于理解模型行为差异、评估流程设计及模型间价值观对比的参考。

### 证据与限制

四个轴仅解释约 15% 的对话间价值观变化；结果基于 Claude.ai 抽样对话与 Claude 自标注，且控制了任务、话题和用户价值观但未证明因果；博客称尚不清楚差异成因及何种差异是可取的，官方自评与用户感知佐证均为主观参照。

[原文](https://www.anthropic.com/research/claude-values-models-languages)
