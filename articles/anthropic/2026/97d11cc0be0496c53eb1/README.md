# 旧版 Claude Security 退役及项目迁移

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-23

博客介绍，旧版 Claude Security 当时已退役，无法再打开或启动扫描。Claude Enterprise 组织的大多数项目已自动迁至公测新版，后者随代码变更扫描仓库，但已归档等部分项目未迁移。发现项及状态会复制，扫描历史和时间表不会；拥有 View all projects 的成员可看到迁移后的私有项目。暂停项目由所有者点击 Resume scans，恢复持续监控，原定时的项目通常自行恢复，均按 token 计费。

### 用途

可作为迁移核查清单，依次检查项目状态、发现项、扫描费用、Webhook 接收器及 API 集成；未迁移项目需联系客户团队。

### 证据与限制

迁移并不覆盖全部项目，也不保留扫描历史、时间表或原 API ID。Slack 以外的 Webhook 使用新签名密钥和格式，不更新验签接收器会丢弃消息；组织级 Webhook 不复制，需组织所有者在 Webhooks 页面重建。新版当时仍处公测。

[原文](https://claude.com/changelog/earlier-claude-security-version-retires)
