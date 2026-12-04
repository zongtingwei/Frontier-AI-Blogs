---
article_id: 289706f5b59c8cf98ad0
source_content_hash: c231065af17872739ab0357c1616f800074ad65e1aec769357903704dfc381a8
generated_at: '2026-12-04T12:17:06+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c231065af17872739ab0
source_anchor: Claude Enterprise organizations can retrieve the transcripts, in beta
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:06+00:00'
  source_content_hash: c231065af17872739ab0357c1616f800074ad65e1aec769357903704dfc381a8
  reading_scope: full_text
---

# Compliance API 可获取 Cowork 云端会话记录

从 claude.ai 网页或移动端启动的 Cowork 会话，当时可通过 Compliance API 获取，便于 Claude Enterprise 组织将其纳入审计流程，该能力处于测试阶段。远程会话列表接口为 GET /v1/compliance/apps/sessions/remote，单份记录由带 session_id 的 messages 接口返回；现有 Compliance Access Key 搭配 read:compliance_user_data 权限即可使用。

**阅读价值：**合规团队可用现有访问密钥拉取指定 Cowork 会话及逐份文字记录，补充网页和移动端活动的审计覆盖。

**证据与限制：**仅明确覆盖从网页或移动端启动的会话，且当时限 Claude Enterprise 组织的测试功能；博客未说明保留期限、延迟或其他会话来源。

[原文](https://claude.com/changelog/compliance-api-cowork-cloud-sessions)
