# Claude Enterprise 安全中心开启测试

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-05

博客介绍，Claude Enterprise 的 Organization settings 新增 security center 测试页面，集中展示 chat、Cowork 和 Claude Code 的安全设置，并与 Anthropic 的配置最佳实践比较；每项控制显示当前值、有建议时的推荐值及设置链接。Owner 和 Primary Owner 可打开页面，借助 attestations 共同审查，集中记录各控制状态并接受风险，还可下载页面作为审计报告；具有 Compliance API 的组织可通过 API 读取相同结果。

### 用途

可用于集中核查 Claude 安全控制、记录审查和风险接受决定，并向审计人员导出报告或通过 Compliance API 获取结果。

### 证据与限制

当时仅面向 Claude Enterprise 测试开放，页面访问限 Owner 和 Primary Owner，API 读取还要求组织具有 Compliance API。安全中心只是指导，不是认证，也不保证符合任何法律或标准。

[原文](https://claude.com/changelog/enterprise-security-center)
