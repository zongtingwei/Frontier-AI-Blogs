# OpenAI介绍ChatGPT Intelligent UI的构建方法

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-18

博客介绍ChatGPT的Intelligent UI系统，让模型用JSX语法、自研组件和JavaScript为每个答案生成专属界面。此前尝试的内联HTML生成慢且移动端WebView易崩溃，预置答案卡片又难以覆盖多样化请求，因此团队构建了服务端编译器、客户端运行时沙箱和平台原生渲染器。通过组件默认样式、流式渲染和token效率优化，上线前将新增栈的CPU开销从翻倍降至低个位数百分比，并用自动化红队测试数据外泄风险。

### 用途

了解ChatGPT响应系统从Markdown演进到动态界面的技术路线与权衡，包括流式编译、状态保持、沙箱安全和性能优化等具体工程决策，可为构建模型生成UI的产品提供参考。

### 证据与限制

内容为OpenAI官方对自家产品的描述，性能与安全数据为其自报，未给出第三方验证；文中天气对比等示例为演示性内容，不构成独立评测。

[原文](https://openai.com/index/how-we-built-intelligent-ui)
