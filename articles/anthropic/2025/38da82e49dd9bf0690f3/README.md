# 与 Diode 合作提升 Claude 自动生成电路板参考设计的能力

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-12

博客介绍 Anthropic 与电路板制造商 Diode Computers 的合作：让 Claude 根据芯片文档，用 Diode 基于 Starlark 的领域专用语言 Zener 自动生成 PCB 参考设计。训练改进针对常见失败模式，如遗漏数据手册中的配置细节、误读参考原理图和误用 Zener。评测采用编码高层次要求的自定义 testbench 评分，盲测中 Diode 的电气工程师在 10 次对比中 8 次更偏好 Claude Sonnet 4.5 的参考设计。

### 用途

了解如何用明确的成功标准和专家评分（testbench）来定义和改进模型在领域专用 agentic 任务上的表现，可作为企业与 Anthropic 合作改进 Claude 的流程范例，也对用 Claude Code 生成硬件设计文档的工程师有参考意义。

### 证据与限制

评测样本来自 Diode 的测试集，偏好判断由 Diode 工程师作出，属企业自报结果，未公开样本量与统计细节；改进体现在 Sonnet 4.5 及后续模型的训练中，结论限于该参考设计任务，不代表其他电气工程任务的泛化表现。

[原文](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)
