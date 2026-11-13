# OWL：ChatGPT Atlas 浏览器背后的进程架构

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-30

文章介绍 Atlas 的 OWL 架构：将 Chromium 浏览器进程移至独立服务层，由 SwiftUI／AppKit 应用经 Mojo 通信，以支持异步启动、界面故障隔离和预编译引擎带来的开发提速。文中进一步说明跨进程合成与输入转发，并介绍智能体模式如何合并弹窗画面、将事件直接送入渲染器，以及用独立内存存储隔离未登录会话。

### 用途

为原生应用集成 Chromium 提供进程边界、渲染桥接和输入路由的设计参考，也展示了浏览器智能体会话隔离的具体思路。

### 证据与限制

属于官方架构说明，未提供系统性性能对照或安全测试结果；实现细节主要针对 macOS，文中使用私有 CALayerHost API，其他平台适用性未说明。

[原文](https://openai.com/index/building-chatgpt-atlas)
