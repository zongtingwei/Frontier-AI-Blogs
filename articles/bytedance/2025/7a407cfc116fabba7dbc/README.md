# Seed1.8 发布通用 Agent 模型

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-18

博客介绍 Seed1.8 支持文本和图像输入，整合搜索、代码与 GUI Agent 能力，可直接理解并操作界面，面向信息检索、代码生成和复杂工作流。它提供三种思考模式以按任务复杂度调整处理，并优化图像编码 token 数量；官方称其语言、多模态和模拟真实工作流评测表现较强，当时可通过火山引擎的 Doubao1.8 入口体验。

### 用途

适合评估需要并行任务、跨领域知识、复杂约束和视觉界面操作的 Agent 场景，也可用较少 Max Video Tokens 的长视频结果及成本—准确率比较辅助部署选型。

### 证据与限制

主要结果位于图片，正文未列出完整分数和测试条件；星号数据来自公开技术报告，标记1来自官方全套成绩，WorldTravel 取五次最佳，部分视频评测含字幕。模拟工作流和基准不等于真实业务可靠性，长期任务、Agent 记忆与自主探索仍属后续优化方向。

[原文](https://seed.bytedance.com/en/blog/official-release-of-seed1-8-a-generalized-agentic-model)
