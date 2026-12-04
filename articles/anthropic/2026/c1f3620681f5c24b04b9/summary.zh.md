---
article_id: c1f3620681f5c24b04b9
source_content_hash: d944a50370c8af55aa8af1a33e97fd438251a7f0faeebe5e6467f314552bc1a3
generated_at: '2026-12-04T12:15:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d944a50370c8af55aa8a
source_anchor: ends their sign-in sessions and trusted devices on every browser and
  device
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:42+00:00'
  source_content_hash: d944a50370c8af55aa8af1a33e97fd438251a7f0faeebe5e6467f314552bc1a3
  reading_scope: full_text
---

# 通过 Admin API 强制成员退出 Claude

博客介绍，Claude Enterprise 管理员当时可调用一次 Admin API，让组织成员退出 Claude。POST /v1/organizations/users/{user_id}/sign_out 会终止其在所有浏览器和设备上的登录会话与受信任设备，并撤销面向该组织的 OAuth 令牌。成员仍留在组织内且可立即重新登录，但 API 密钥、已运行的云会话和计划例程不会被终止。

**阅读价值：**笔记本遗失或账户异常时，可用于快速结束该成员的网页和客户端访问，并据此安排后续安全检查。

**证据与限制：**端点当时处于测试阶段，需要 admin-user-sign-out-2026-10-08 请求头；API 密钥、云会话和计划例程须另行检查处理。

[原文](https://claude.com/changelog/sign-out-everywhere)
