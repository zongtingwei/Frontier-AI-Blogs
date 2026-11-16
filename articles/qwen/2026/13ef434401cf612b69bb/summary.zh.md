---
article_id: 13ef434401cf612b69bb
source_content_hash: b407af5993cb321d65e569a0cb8a60eec03979db6e5f3a91a30784b2ac5caef4
generated_at: '2026-11-16T07:18:19+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: b407af5993cb321d65e5
source_anchor: Without processing every frame, it can focus limited compute and token
  budgets on the relevant segments
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:18:19+00:00'
  source_content_hash: b407af5993cb321d65e569a0cb8a60eec03979db6e5f3a91a30784b2ac5caef4
  reading_scope: full_text
---

# Qwen3.8-Omni-Flash：长音视频理解、工具执行与实时交互

博客介绍了支持百万 token 上下文及文本、图像、音频、视频输入的 Qwen3.8-Omni-Flash，通过按问题逐步定位证据、规划任务和调用工具，完成会议整理、视频翻译与剪辑等流程。官方报告，在 OmniVideoBench 上，智能体模式将准确率由63.4提高至67.8，token 消耗减少约45.7%。文章还介绍了将视频转为图文笔记和可复用技能的插件，以及面向连续音视频交互的 Realtime 模型与开源运行框架。

**阅读价值：**可参考其按需检索视频片段的方法设计长视频问答流程，并借助文中的时间戳、说话人对齐和 JSON Schema 示例组织可检索资料；插件说明提供了会议记录、教程笔记和视频制作的集成路径。

**证据与限制：**结果来自官方评测与应用展示，部分基准为内部构建，不同任务使用不同智能体框架，不能据此推断所有实际场景的效果。四川话识别改进是在同一评估集反馈下迭代得到，文中未报告独立外部测试；产品接口与开源组件描述反映博客发布时状态。

[原文](https://qwen.ai/blog?id=qwen3.8-omni-flash)
