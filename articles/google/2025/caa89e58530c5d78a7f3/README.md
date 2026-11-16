# Gemini Deep Research 开放 API 接入与深度检索评测

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-11

博客介绍通过 Interactions API 接入的 Gemini Deep Research，以 Gemini 3 Pro 为推理核心，反复规划、检索、阅读并补齐信息缺口，支持融合上传文件与网页、细粒度引用和 JSON 输出。官方报告其在完整 HLE、DeepSearchQA、BrowseComp 上分别取得 46.4%、66.1%、59.2%。同期开放的 DeepSearchQA 包含覆盖17个领域的900个人工构建任务，评估答案完整性、精确性和检索召回。

### 用途

可用于设计结合内部文件与公开网页的研究报告流程，并参考 DeepSearchQA 构建多步检索与答案完整性评测。

### 证据与限制

成绩来自官方报告；多路径验证的 pass@8 与 pass@1 比较仅使用200题子集。金融与生物技术案例属于早期反馈和初步研究应用，不构成药物安全、湿实验或临床验证；原生图表、MCP 和 Vertex AI 接入当时仍属后续计划。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/deep-research-agent-gemini-api)
