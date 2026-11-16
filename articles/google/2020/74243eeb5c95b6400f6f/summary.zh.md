---
article_id: 74243eeb5c95b6400f6f
source_content_hash: 01f92b04472fdb4aafc8e603a4aed404b7e788bf7658fb735da90ad94844dd7e
generated_at: '2026-11-16T12:41:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 01f92b04472fdb4aafc8
source_anchor: We’ve launched a new Google Chat standalone app. The app is a
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:39+00:00'
  source_content_hash: 01f92b04472fdb4aafc8e603a4aed404b7e788bf7658fb735da90ad94844dd7e
  reading_scope: full_text
---

# 新版 Google Chat 独立应用（PWA）发布

博客介绍 Google 推出了新的 Google Chat 独立应用，采用渐进式 Web 应用（PWA）形式，可在装有 Chrome 浏览器的桌面设备上运行。安装后与操作系统集成， behaves 类似原生应用，可快速查找和联系人、房间和机器人沟通。博客当时建议管理员卸载旧的基于 electron 的应用，并通过管理控制台部署新应用。

**阅读价值：**了解当时 Chat PWA 的部署方式：基于 Chrome 73 及以上版本，支持 Windows、macOS、Chrome OS 和 Linux，应用随 Chrome 自动更新，管理员可在管理控制台统一分发。

**证据与限制：**内容为 2020 年的产品公告，描述的是当时的部署建议和兼容性要求，不代表当前产品状态。

[原文](https://workspaceupdates.googleblog.com/2020/05/use-new-google-chat-app.html)
