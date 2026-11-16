# Gemini API File Search 扩展多模态检索、元数据过滤与页码引用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-05

博客介绍 Gemini API File Search 的多模态扩展：借助 Gemini Embedding 2 联合处理图像和文本，使应用能按自然语言描述检索视觉内容。新增自定义键值元数据，可在查询时按部门、状态等条件缩小范围；页码引用则记录索引信息对应的原文页数，帮助核查回答来源。文章还给出创建多模态文件库、上传图片并调用检索工具的 Python 示例。

### 用途

可为混合图文知识库设计提供参考：用语义检索定位视觉材料，用元数据限制检索范围，再用页码将答案连接到可人工核查的出处。

### 证据与限制

准确率、延迟和上下文节省等收益主要来自客户证言，缺少统一基准和完整测试条件；其中“消除幻觉”的客户表述不能视为系统保证，页码引用也不等于答案已获验证。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/expanded-gemini-api-file-search-multimodal-rag)
