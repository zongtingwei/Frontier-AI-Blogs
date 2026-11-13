# 在开发者控制台中生成更好的提示词

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-05-20

文章介绍当时 Anthropic Console 的提示词生成器：用户描述任务与输出要求后，Claude 生成可编辑模板，运用角色设定、思考步骤、XML 分区和输入输出示例。模板变量支持替换不同数据开展评估；ZoomInfo 案例称，该功能帮助其数天内形成 RAG 应用 MVP，并将提示词优化时间减少80%。

### 用途

为初学者提供结构化提示词的具体写法，也说明如何利用参数化模板在多种输入情境下检查应用表现。

### 证据与限制

生成模板并不保证结果正确或达到生产要求；80%的时间节省来自单一客户自报，缺少独立对照，且所给文本中的一处代码示例未正常呈现。

[原文](https://claude.com/resources/articles/prompt-generator)
