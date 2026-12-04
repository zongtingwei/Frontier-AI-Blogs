# Compliance API 可返回 Claude Tag 会话记录

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-03

博客介绍，Claude Enterprise 组织的 Compliance API 远程会话端点当时以测试版返回 Slack 中发起的 Claude Tag 会话转录，包括自托管 runner 池上的会话，使其可与聊天和 Cowork 会话一并接受合规审查。现有 Compliance Access Key 配合 read:compliance_user_data 权限范围即可使用，无需额外开启功能。由提及触发的会话属于 Claude 的代理而非个人，因此按 user_ids[] 过滤的列表会将其排除。

### 用途

合规团队可把 Slack 中交给 Claude 的内容纳入现有审查流程，并避免误解用户过滤结果的覆盖范围。

### 证据与限制

功能当时仅限 Claude Enterprise 测试版；提及触发的会话不会出现在 user_ids[] 过滤列表中，检索时需另行考虑。

[原文](https://claude.com/changelog/compliance-api-claude-tag)
