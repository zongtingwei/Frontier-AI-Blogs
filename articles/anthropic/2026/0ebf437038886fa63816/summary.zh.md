---
article_id: 0ebf437038886fa63816
source_content_hash: 615b0d37eeec2e92cb88ae0a5a79fcc0b7155ef1bc7b98de409fd8631f996145
generated_at: '2026-12-04T12:15:59+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 615b0d37eeec2e92cb88
source_anchor: Auto-connect is in beta and works with connectors whose provider
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:58+00:00'
  source_content_hash: 615b0d37eeec2e92cb88ae0a5a79fcc0b7155ef1bc7b98de409fd8631f996145
  reading_scope: full_text
---

# 插件可在成员登录 Claude 时自动连接

博客介绍，符合条件的 Team 和 Enterprise 计划管理员当时可只配置一次插件，即使没有身份提供商，邮箱匹配的成员登录 Claude 时也会自动连接。连接只检查组织成员身份并按邮箱匹配，不检查 SSO、MFA 或应用自身登录规则；成员离职后 Claude 停止为其登录，但服务已授予的访问会持续至过期，邮箱复用前还须从该服务移除成员。设置时需在 Managed authorization 下选择 Claude-issued，再由所连应用的管理者将签发方 URL 添加为受信任签发方。

**阅读价值：**可集中减少成员逐项连接插件的操作，同时为离职撤权和邮箱复用提供明确检查步骤。

**证据与限制：**自动连接当时为测试版，仅适用于提供商支持该功能的连接器，且不验证 SSO、MFA 或应用登录规则；已有授权不会随离职立即撤销。插件开发者可另行添加支持。

[原文](https://claude.com/changelog/plugins-auto-connect-at-login)
