# Claude 2.1 的长上下文提示方法

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-12-06

文章分析 Claude 2.1 在20万 token 文档中检索单句信息时的表现，认为部分失败源于模型不愿依据突兀插入的句子作答，而不一定是未检索到信息。官方在复现测试中，将“Here is the most relevant sentence in the context:”置于回答开头，使原测试得分从27%升至98%，说明先引导模型寻找相关原句能够改变这类任务的作答行为。

### 用途

为长文档问答调试提供参考：可分别检查信息定位能力与作答意愿，并尝试先提取证据句再回答的提示方式。

### 证据与限制

提升来自特定单句检索评测及官方复现，不代表所有长文档任务都达到98%准确率。关于模型因句子突兀而迟疑的解释是作者推断，不能视为已确定的内部机制。

[原文](https://claude.com/resources/articles/claude-2-1-prompting)
