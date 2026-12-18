---
article_id: 3556c47e80db65b8a163
source_content_hash: 90ba102815142ba913438f3cee0251723086dae80a118f8f0a7bd5d5db0c550b
generated_at: '2026-12-18T01:56:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 90ba102815142ba91343
source_anchor: running Chromium’s browser process outside of the main Atlas app process
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:05+00:00'
  source_content_hash: 90ba102815142ba913438f3cee0251723086dae80a118f8f0a7bd5d5db0c550b
  reading_scope: full_text
---

# OpenAI 介绍 ChatGPT Atlas 浏览器的 OWL 架构设计

博客介绍 OpenAI 为 ChatGPT Atlas 浏览器自研的架构层 OWL（OpenAI's Web Layer）：将 Chromium 浏览器进程移出主应用进程，作为独立的 OWL Host 运行，Atlas 应用作为 OWL Client 通过 Chromium 的 Mojo IPC 与其通信，并为此编写了 Swift 和 TypeScript 绑定。渲染方面通过共享合成容器将网页像素跨进程嵌入 NSView；输入事件由 Swift 客户端先转换为 WebInputEvent 再转发，未处理的事件会重新合成为 NSEvent 返回应用。UI 用 SwiftUI、AppKit 和 Metal 全部重写，Chromium 以预编译二进制内部分发，使大多数工程师无需本地构建 Chromium。Agent 模式下，弹窗元素被合成回整屏图像供计算机使用模型使用；代理生成的事件直接路由到渲染器以保持沙箱边界；代理会话可用 StoragePartition 启动隔离的内存存储，结束后丢弃全部 cookie 和站点数据。

**阅读价值：**了解浏览器引擎与应用进程解耦的具体做法，包括 IPC 绑定、跨进程渲染合成、输入事件转发，以及 Agent 模式下的渲染合成与存储隔离实现细节，可用于参考类似架构分层与沙箱隔离设计。

**证据与限制：**内容基于官方对 macOS 平台 Atlas/OWL 实现的工程说明，涉及 macOS 私有 API（如 CALayerHost）；描述为博客发布当时的设计，性能与行为未附独立评测数据。

[原文](https://openai.com/index/building-chatgpt-atlas)
