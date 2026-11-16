# Google Workspace 引入 Trusted Types

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-02-23

博客介绍 Google Docs、Sheets、Slides、Forms、Sites、Jamboard、Drawings、Drive 和 Calendar 使用 Trusted Types 加强客户端安全，为 DOM API 增加保护层。强制模式要求第三方扩展在向 DOM API 赋值时使用类型化对象而非字符串，并在内容安全策略中加入 Trusted Types 指令。文中记录了 2023 年 4 月暂停部分服务 rollout、8 月完成全面推出的更新。

### 用途

开发者可据此检查会修改 DOM API 的 Chrome 扩展，移除违规代码、使用库或创建 Trusted Types policy，以降低扩展兼容性问题。

### 证据与限制

博客说明的是客户端安全机制和发布过程，不提供安全效果的独立测量。无障碍设备行为据称不变，但第三方扩展仍需自行检查违规情况。

[原文](https://workspaceupdates.googleblog.com/2023/02/trusted-types-in-google-workspace.html)
