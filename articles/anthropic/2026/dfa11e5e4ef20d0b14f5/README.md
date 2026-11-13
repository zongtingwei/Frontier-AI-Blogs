# Kepler 如何借助 Claude 构建可核验的金融 AI

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-30

文章介绍 Kepler 将 Claude 的问题理解与多步规划，同确定性检索、财务公式计算和来源追踪分离，支持分析师将结果追溯至原始文件的具体条目。团队以金融本体、权限控制和分阶段评估约束流程，当时分别使用 Opus 4.7 和 Sonnet 4.6 处理复杂推理与受限高吞吐任务。公司报告其专用模型在财务标签映射等任务上达到94%准确率，并在每次提示或模型变更后运行数千案例检查。

### 用途

为需要审计的文档分析系统提供模块化设计参考：让模型解释问题，让专门引擎检索与计算，并从一开始保存结果来源。

### 证据与限制

准确率及模型比较来自企业自报，未披露完整测试集和比较条件；确定性执行与来源可追踪并不自动保证输入、定义或推理正确，医疗和法律扩展仅为应用设想。

[原文](https://claude.com/resources/articles/how-kepler-built-verifiable-ai-for-financial-services-with-claude)
