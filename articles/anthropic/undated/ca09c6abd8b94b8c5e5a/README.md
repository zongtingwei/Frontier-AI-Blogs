# JetBrains 通过 Amazon Bedrock 将 Claude 融入开发工具

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 JetBrains 通过 Amazon Bedrock 将 Claude 接入 IDE 功能与多模型编码智能体 Junie，用于文档生成、重构及复杂开发任务。内部基准报告，相较一个未具名模型，文档生成指标提高 19%，以语法正确性衡量的重构成功表现提高 59%。Junie 的流程包括接受任务、探索项目、提交计划供开发者审阅，再实施和测试代码，以兼顾自主执行与开发者控制。

### 用途

可参考其将模型能力嵌入 IDE、通过任务评测选择模型，并在改动前安排计划审阅的编码智能体设计。

### 证据与限制

比较模型、数据集和完整评测方法未披露；chrF 文本相似度与语法正确率不能直接代表文档事实准确或代码功能正确，任务完成率也仅适用于其评测范围。

[原文](https://claude.com/customers/jetbrains)
