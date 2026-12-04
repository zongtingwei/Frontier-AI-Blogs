---
article_id: 9af0a2af66470f6ee9df
source_content_hash: 83af63a0d2290ad9e5774d4a2c2eb2590fef350e00c782a16453aff1a7ff9f9c
generated_at: '2026-12-04T12:15:59+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 83af63a0d2290ad9e577
source_anchor: There's no sandbox between Claude and a member's apps, and what's on
  screen
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:59+00:00'
  source_content_hash: 83af63a0d2290ad9e5774d4a2c2eb2590fef350e00c782a16453aff1a7ff9f9c
  reading_scope: full_text
---

# Team 与 Enterprise 版测试 Computer Use

博客介绍，Team 和 Enterprise 组织当时可逐步启用 Computer Use，让 Claude 在 Mac 或 Windows 的 Claude Desktop 中截图，并操作成员批准的应用。该测试功能只适用于开启 Chat and Cowork unified 的新 Claude 体验，不适用于 Claude Code 或单独通过“Cowork”选项启动的任务；功能默认关闭，所有者和主要所有者可控制开关及应用允许、阻止列表。

**阅读价值：**为组织评估桌面自动化的授权范围提供依据，并提示在开启前审查应用列表、文件风险和停用后的权限回收时间。

**证据与限制：**Claude 与成员应用之间没有沙盒，屏幕内容可能诱发非预期操作；经批准应用可打开、修改或删除已连接文件夹之外的文件，文件夹限制和 Read only 均不适用。列表存在缺口，关闭功能或修改列表可能约需一小时或更久，期间保留原访问权限。采用 HIPAA-ready 配置、Claude Code 零数据保留、客户管理加密密钥或 FERPA、K-12 设置等部分组织不可用。

[原文](https://claude.com/changelog/computer-use-beta-team-enterprise)
