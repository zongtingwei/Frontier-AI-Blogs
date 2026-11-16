# Google AI Studio 全栈应用开发升级：数据库、认证与外部服务

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-18

博客介绍 Google AI Studio 的全栈开发升级，由 Google Antigravity 编码代理支持多人实时交互、外部库安装、跨会话续接及更复杂的项目编辑。代理检测到数据库或登录需求后，经用户批准可配置 Cloud Firestore 和 Firebase Authentication；外部服务凭据由 Secrets Manager 保存，并新增 Next.js 支持。官方还展示了多人游戏、实时协作和食谱管理等示例。

### 用途

可用于了解从提示生成界面进一步接入持久化数据、用户登录和第三方 API 的开发流程，并参考示例设计协作型应用。

### 证据与限制

功能说明与示例不等于独立的生产可靠性或安全性验证；内部已构建数十万个应用属于官方自报，正文未说明质量评估。当时 Workspace 集成和一键转入 Google Antigravity 仍在开发。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/full-stack-vibe-coding-google-ai-studio)
