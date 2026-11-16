# Gemini API 扩展结构化输出的 JSON Schema 支持与字段排序

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-05

博客宣布为当时所有积极维护的 Gemini 模型扩展 JSON Schema 支持，使 Pydantic 和 Zod 可直接配合 API 使用，并新增联合类型、递归引用、数值上下界、空值及元组式数组等支持。Gemini 2.5 及后续模型还按 schema 的键顺序输出字段，这一行为同样适用于 OpenAI 兼容 API；合作伙伴案例涉及品牌属性提取及多阶段模型流水线中的助手配置自动化。

### 用途

为数据提取、数据库填充及多智能体之间的结构化数据传递提供接口设计参考，并展示使用 Pydantic 定义和校验输出的示例。

### 证据与限制

格式符合 schema 不等于内容事实正确；原文未提供全面的 JSON Schema 兼容性测试，合作伙伴关于可靠性与成本收益的描述也没有量化对照结果。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-structured-outputs)
