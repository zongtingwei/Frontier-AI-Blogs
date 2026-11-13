# Anthropic API 推出文档引用功能 Citations

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-23

文章介绍 Citations：将用户提供的 PDF 或纯文本按句切分，也允许自定义分块，使 Claude 回答能够引用具体原文位置，并集成到 Messages API。官方内部评测称引用召回准确率最高提升百分之十五，客户案例报告来源与格式错误减少；文中说明文档处理按输入计费，而返回的引用原文不收取输出 token 费用。

### 用途

为文档摘要、跨文档问答和客服系统提供来源追溯方案，可减少自行设计引用提示和维护格式的工作。

### 证据与限制

内部评测缺少完整方法说明，客户报告的错误归零仅限其应用，不能证明回答普遍无幻觉。引用指向原文也不保证原文真实或推论成立，模型支持范围与价格均为当时信息。

[原文](https://claude.com/resources/articles/introducing-citations-api)
