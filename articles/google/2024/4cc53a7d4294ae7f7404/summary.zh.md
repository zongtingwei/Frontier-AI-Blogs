---
article_id: 4cc53a7d4294ae7f7404
source_content_hash: 0f73c8f1b2ba60c51c1d726834151bb81ee3fad1ccd67d65cc1c6b321d6f966d
generated_at: '2026-11-16T11:28:10+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0f73c8f1b2ba60c51c1d
source_anchor: It is at the application level that we see both greater potential for
  privacy harms
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:10+00:00'
  source_content_hash: 0f73c8f1b2ba60c51c1d726834151bb81ee3fad1ccd67d65cc1c6b321d6f966d
  reading_scope: full_text
---

# 生成式 AI 隐私设计与应用层保护的政策主张

博客介绍 Google 的生成式 AI 与隐私政策工作论文，主张从开发到部署嵌入数据最小化、透明度和用户控制，并区分模型训练与面向用户的应用两个阶段。文章认为，训练中的少量个人数据可帮助理解语言关系、减少偏差，而应用层更适合通过输出过滤和自动删除降低隐私风险；同时提出利用 AI 分析隐私反馈，并发展合成数据和差分隐私等技术。

**阅读价值：**可为制定 AI 隐私评审框架提供参考，分别检查训练数据用途、应用输出泄露风险、信息保留机制以及用户透明度和控制措施。

**证据与限制：**应用层保护更有效、个人数据可减少偏差等属于文中政策论点，博客未提供量化比较或实验结果，也未证明这些措施能够完全阻止个人信息泄露。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/designing-for-privacy-in-an-ai-world)
