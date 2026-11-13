---
article_id: e71cfbd8fc5edbdfa224
source_content_hash: 2c2109f688b66268ccc08dc16d4ce25b8c499ec255a5e8a7182c71bd874811b7
generated_at: '2026-11-13T07:38:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d5e260ddd6530
source_anchor: The generated prompt templates are also editable, allowing you to quickly
  tweak them for optimal performance.
validation: schema, Chinese text, exact source anchor, source version
---

# 在开发者控制台中生成更好的提示词

文章介绍当时 Anthropic Console 的提示词生成器：用户描述任务与输出要求后，Claude 生成可编辑模板，运用角色设定、思考步骤、XML 分区和输入输出示例。模板变量支持替换不同数据开展评估；ZoomInfo 案例称，该功能帮助其数天内形成 RAG 应用 MVP，并将提示词优化时间减少80%。

**阅读价值：**为初学者提供结构化提示词的具体写法，也说明如何利用参数化模板在多种输入情境下检查应用表现。

**证据与限制：**生成模板并不保证结果正确或达到生产要求；80%的时间节省来自单一客户自报，缺少独立对照，且所给文本中的一处代码示例未正常呈现。

[原文](https://claude.com/resources/articles/prompt-generator)
