---
article_id: b3db646d86cce70fafc8
source_content_hash: 5cdad2209830056c5ff8fa02ed319ac0770e06a610d8b60208f981bda7bf9bd6
generated_at: '2026-11-25T00:46:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5cdad2209830056c5ff8
source_anchor: use Claude artifacts to create, run, and share desktop apps
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:46:58+00:00'
  source_content_hash: 5cdad2209830056c5ff8fa02ed319ac0770e06a610d8b60208f981bda7bf9bd6
  reading_scope: full_text
---

# Claude artifacts 可安装为 Mac 和 Windows 桌面应用

博客介绍 Claude 推出 "Install as app" beta 功能，可将 artifacts 安装为 Mac 和 Windows 桌面应用，拥有独立图标和窗口，支持通知、菜单栏/系统托盘项，并在 artifact 编辑后自动更新。权限分三级：默认（等同浏览器能力）、应用权限、完全计算机访问；应用请求经用户许可，Team 和 Enterprise 管理员可控制权限开关。官方展示了 Linnet 图像编辑器、Sift 文件整理、Tern 终端等示例应用。

**阅读价值：**了解如何把常用 artifact 安装为桌面应用：更新 Claude for Mac/Windows 后在 Share 菜单选择 "Install as app"，无需打包签名或 API key；可用于评估各计划可用性及权限配置。

**证据与限制：**功能当时处于 beta，HIPAA-ready 组织和混合部署不可用；Enterprise 默认关闭需所有者开启；应用需在线并登录 Claude 打开，Claude Docs、Slides、Sheets 不可安装；应用对 Claude 的请求计入套餐用量限制；Anthropic 不审核应用，完全访问仅限自建或组织内应用。

[原文](https://claude.com/resources/articles/install-as-app)
