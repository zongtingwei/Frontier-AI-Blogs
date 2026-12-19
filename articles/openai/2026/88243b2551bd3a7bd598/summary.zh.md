---
article_id: 88243b2551bd3a7bd598
source_content_hash: a3d194053802b8aa2052f1848af49b2cde991065a2f3a9a0d5df2d7d31b2b919
generated_at: '2026-12-19T06:30:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a3d194053802b8aa2052
source_anchor: a server-side compiler that turns the model’s response into a JavaScript
  program
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:15+00:00'
  source_content_hash: a3d194053802b8aa2052f1848af49b2cde991065a2f3a9a0d5df2d7d31b2b919
  reading_scope: full_text
---

# OpenAI介绍ChatGPT Intelligent UI的构建方法

博客介绍ChatGPT的Intelligent UI系统，让模型用JSX语法、自研组件和JavaScript为每个答案生成专属界面。此前尝试的内联HTML生成慢且移动端WebView易崩溃，预置答案卡片又难以覆盖多样化请求，因此团队构建了服务端编译器、客户端运行时沙箱和平台原生渲染器。通过组件默认样式、流式渲染和token效率优化，上线前将新增栈的CPU开销从翻倍降至低个位数百分比，并用自动化红队测试数据外泄风险。

**阅读价值：**了解ChatGPT响应系统从Markdown演进到动态界面的技术路线与权衡，包括流式编译、状态保持、沙箱安全和性能优化等具体工程决策，可为构建模型生成UI的产品提供参考。

**证据与限制：**内容为OpenAI官方对自家产品的描述，性能与安全数据为其自报，未给出第三方验证；文中天气对比等示例为演示性内容，不构成独立评测。

[原文](https://openai.com/index/how-we-built-intelligent-ui)
