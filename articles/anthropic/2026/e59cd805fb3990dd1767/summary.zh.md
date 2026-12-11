---
article_id: e59cd805fb3990dd1767
source_content_hash: 3c5de03fff585345f86608e8e9b88de9a110478c851da9512a02b17d80a56305
generated_at: '2026-12-11T03:01:03+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3c5de03fff585345f866
source_anchor: an open standard built on OAuth, so you can trace each agent across
  your systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:02+00:00'
  source_content_hash: 3c5de03fff585345f86608e8e9b88de9a110478c851da9512a02b17d80a56305
  reading_scope: full_text
---

# Workload Authorization Grant 开放 beta 测试

博客当时介绍，Workload Authorization Grant（WAG）基于 OAuth 开放标准，可为每个 agent 分配独立短期凭据，便于跨系统追踪，并能在不更换共享密钥的情况下切断单个 agent。用户可在 Claude Tag 的“Admin settings > Claude Tag > Federated agent access”中连接 OAuth 授权服务器开始使用。

**阅读价值：**适用于需要按 agent 区分身份、审计跨系统活动并单独撤销访问权限的部署。

**证据与限制：**WAG 当时在 Claude Tag 中为公开 beta，在 Claude Managed Agents 中为需申请访问权限的私密 beta。

[原文](https://claude.com/changelog/workload-authorization-grant-beta)
