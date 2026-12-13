# Anthropic发布BioMysteryBench评测Claude生物信息学能力

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-29

博客介绍Anthropic的BioMysteryBench：由领域专家基于真实测序等数据编写的99道生物信息学问题，答案来自数据可控属性或正交验证的元数据，具有客观基准真值。Claude在容器中使用标准生信工具、数据库和分析代码作答；76题有人类专家解答作为基线，23题为人类专家未能解答的困难题。结果显示Claude各代能力快速提升，最新模型可靠解答多数人类可解题，Claude Mythos Preview在人类困难题上达到30%解答率，部分任务优于五名专家小组；模型策略包括利用内部知识库和不确定性下叠加多种方法交叉验证。

### 用途

了解该基准的设计思路（方法无关、客观答案、允许超人类问题）可用于参考如何评测AI科学能力；研究者可从Hugging Face获取BioMysteryBench-preview数据集测试模型，并借鉴模型在不确定时多方法收敛的策略改进分析流程。

### 证据与限制

结果为Anthropic官方自报的基准评测，仅覆盖生物信息学分析任务，不等同于湿实验验证或临床结果；人类困难题无法排除题目本身不可解的可能；Genentech与Roche的CompBioBench结果亦为其官方报告，数值以原文为准。

[原文](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench)
