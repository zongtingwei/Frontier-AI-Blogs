---
article_id: 97d11cc0be0496c53eb1
source_content_hash: 87f4d7bbac77fcf307527ed7788e70ed3edbc4bc443164061d13f9af3ad9e2ff
generated_at: '2026-12-04T12:15:58+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 87f4d7bbac77fcf30752
source_anchor: Most projects in Claude Enterprise organizations have moved automatically
  to the latest version
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:57+00:00'
  source_content_hash: 87f4d7bbac77fcf307527ed7788e70ed3edbc4bc443164061d13f9af3ad9e2ff
  reading_scope: full_text
---

# 旧版 Claude Security 退役及项目迁移

博客介绍，旧版 Claude Security 当时已退役，无法再打开或启动扫描。Claude Enterprise 组织的大多数项目已自动迁至公测新版，后者随代码变更扫描仓库，但已归档等部分项目未迁移。发现项及状态会复制，扫描历史和时间表不会；拥有 View all projects 的成员可看到迁移后的私有项目。暂停项目由所有者点击 Resume scans，恢复持续监控，原定时的项目通常自行恢复，均按 token 计费。

**阅读价值：**可作为迁移核查清单，依次检查项目状态、发现项、扫描费用、Webhook 接收器及 API 集成；未迁移项目需联系客户团队。

**证据与限制：**迁移并不覆盖全部项目，也不保留扫描历史、时间表或原 API ID。Slack 以外的 Webhook 使用新签名密钥和格式，不更新验签接收器会丢弃消息；组织级 Webhook 不复制，需组织所有者在 Webhooks 页面重建。新版当时仍处公测。

[原文](https://claude.com/changelog/earlier-claude-security-version-retires)
