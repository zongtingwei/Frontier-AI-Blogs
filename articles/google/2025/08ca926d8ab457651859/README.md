# Gemini API 推出托管式 File Search 检索工具

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-06

博客介绍 Gemini API 内置的托管式 RAG 工具 File Search，自动处理文件存储、分块、嵌入与检索上下文注入，并通过 generateContent 返回带来源引用的回答，支持 PDF、DOCX 等格式。当时存储和查询时的嵌入生成免费，首次索引按适用嵌入模型计费，文中列出的价格为每百万 token 0.15 美元；早期用户 Beam 报告跨库并行检索可在两秒内汇总结果。

### 用途

为文档问答、内部知识助手和内容检索提供集成参考；文中代码演示创建检索库、上传文件、调用模型及读取来源元数据。

### 证据与限制

两秒内汇总结果是 Beam 的早期使用反馈，原文未提供统一测试条件或独立评测；准确性提升也未给出量化结果，价格属于发布时信息。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/file-search-gemini-api)
