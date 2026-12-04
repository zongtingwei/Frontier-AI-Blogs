---
article_id: ffa5eaee94885cbf247c
source_content_hash: 87a292121af7c411a021fa32566d8c0a1bf2567a3a325a39c5584c3094412628
generated_at: '2026-12-04T12:17:07+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 87a292121af7c411a021
source_anchor: The SDK runs the tool loop, applies the URL and file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:07+00:00'
  source_content_hash: 87a292121af7c411a021fa32566d8c0a1bf2567a3a325a39c5584c3094412628
  reading_scope: full_text
---

# Python 和 TypeScript SDK 支持浏览器与计算机工具循环

博客介绍，Python 和 TypeScript SDK 当时分别为浏览器使用工具和计算机使用工具提供测试版类。开发者继承相应类，为每个驱动自有浏览器或桌面自动化的工具添加一个方法；SDK 负责运行工具循环、执行用户设置的浏览器 URL 和文件策略，并调用审批回调。

**阅读价值：**可减少自行编排工具循环的重复代码，把开发工作集中在特定环境的自动化方法与审批集成上。

**证据与限制：**功能当时处于测试版，且只适用于基于这两类工具的开发；浏览器或桌面自动化的具体方法仍需自行实现，博客未提供性能或兼容性评测。

[原文](https://claude.com/changelog/sdk-browser-computer-use-classes)
