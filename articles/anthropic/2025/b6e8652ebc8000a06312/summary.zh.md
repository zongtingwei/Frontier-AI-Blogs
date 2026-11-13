---
article_id: b6e8652ebc8000a06312
source_content_hash: b85a025477586dd641a646e82ae4e8b6866703d7e784da5122465e307ab2c0b0
generated_at: '2026-11-13T07:27:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 389a5e8d7a6a2c
source_anchor: Claude can now provide detailed references to the exact sentences and
  passages it uses
validation: schema, Chinese text, exact source anchor, source version
---

# Anthropic API 推出文档引用功能 Citations

文章介绍 Citations：将用户提供的 PDF 或纯文本按句切分，也允许自定义分块，使 Claude 回答能够引用具体原文位置，并集成到 Messages API。官方内部评测称引用召回准确率最高提升百分之十五，客户案例报告来源与格式错误减少；文中说明文档处理按输入计费，而返回的引用原文不收取输出 token 费用。

**阅读价值：**为文档摘要、跨文档问答和客服系统提供来源追溯方案，可减少自行设计引用提示和维护格式的工作。

**证据与限制：**内部评测缺少完整方法说明，客户报告的错误归零仅限其应用，不能证明回答普遍无幻觉。引用指向原文也不保证原文真实或推论成立，模型支持范围与价格均为当时信息。

[原文](https://claude.com/resources/articles/introducing-citations-api)
