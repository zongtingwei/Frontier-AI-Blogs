---
article_id: f13c842a480003a4086b
source_content_hash: 68150b6beded451536c630967e4a1b4ab3d635cd971276565bdec620dcbe8cf0
generated_at: '2026-11-16T11:22:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 68150b6beded451536c6
source_anchor: It captures the page number for every piece of indexed information.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:28+00:00'
  source_content_hash: 68150b6beded451536c630967e4a1b4ab3d635cd971276565bdec620dcbe8cf0
  reading_scope: full_text
---

# Gemini API File Search 扩展多模态检索、元数据过滤与页码引用

博客介绍 Gemini API File Search 的多模态扩展：借助 Gemini Embedding 2 联合处理图像和文本，使应用能按自然语言描述检索视觉内容。新增自定义键值元数据，可在查询时按部门、状态等条件缩小范围；页码引用则记录索引信息对应的原文页数，帮助核查回答来源。文章还给出创建多模态文件库、上传图片并调用检索工具的 Python 示例。

**阅读价值：**可为混合图文知识库设计提供参考：用语义检索定位视觉材料，用元数据限制检索范围，再用页码将答案连接到可人工核查的出处。

**证据与限制：**准确率、延迟和上下文节省等收益主要来自客户证言，缺少统一基准和完整测试条件；其中“消除幻觉”的客户表述不能视为系统保证，页码引用也不等于答案已获验证。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/expanded-gemini-api-file-search-multimodal-rag)
