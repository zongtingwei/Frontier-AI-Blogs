# Gemini API 文档 MCP 与开发技能组合的编码评测

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-01

博客介绍两种互补工具，用于缓解编码智能体因训练数据截止而生成过时 Gemini API 代码的问题：Docs MCP 连接当时最新的文档、SDK 和模型信息，Developer Skills 提供最佳实践、资源链接与 SDK 使用模式。官方报告，两者结合在其评测集上达到 96.3% 通过率，且相比普通提示，每个正确答案消耗的 token 减少 63%。

### 用途

为维护 Gemini API 集成提供可参考的方法：同时向编码智能体提供更新后的技术资料和明确的实现规范，并用任务通过率与每个正确答案的 token 消耗评估效果。

### 证据与限制

结果来自官方自有评测集；原文未说明样本量、任务构成、模型配置或统计不确定性，不能推断所有代码库都会获得同等收益。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills)
