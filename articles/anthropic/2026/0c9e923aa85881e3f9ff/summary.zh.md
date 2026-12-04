---
article_id: 0c9e923aa85881e3f9ff
source_content_hash: 79ff68d389fc4f1f913bfcfc81bff3cdbb5303f688d3d2c6a69dafa1bb5a3d14
generated_at: '2026-12-04T12:17:22+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 79ff68d389fc4f1f913b
source_anchor: Claude Code can now capture its work as an
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:21+00:00'
  source_content_hash: 79ff68d389fc4f1f913bfcfc81bff3cdbb5303f688d3d2c6a69dafa1bb5a3d14
  reading_scope: full_text
---

# Claude Code 可将工作生成可分享交互页面

博客介绍，当时 Claude Code 可依据完整会话上下文，将工作保存为实时交互网页 artifact，用于拉取请求讲解、系统说明、仪表盘和发布清单，并随会话推进更新。页面默认仅作者可见，管理员可通过组织开关和角色范围管理访问、设置保留策略，并借助 Compliance API 获取可见性；该测试版面向 Team 和 Enterprise 组织，可从 CLI 和桌面应用创建，页面能在任意浏览器打开。

**阅读价值：**可把编码会话中的过程与结果整理成可交互、可更新的说明材料，同时由组织控制访问范围、保留期限和合规可见性。

**证据与限制：**功能处于测试版且仅限指定组织计划；默认私有并不替代管理员配置，博客也未说明页面支持的交互类型、更新可靠性或分享权限细节。

[原文](https://claude.com/changelog/claude-code-artifacts-beta)
