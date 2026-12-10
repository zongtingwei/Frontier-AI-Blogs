# Microsoft 365 连接器写入工具将默认开启

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

从 12 月 9 日起，对于 11 月 9 日前首次添加 Microsoft 365 连接器的符合条件的 Team 和 Enterprise 组织，原本默认关闭且未被管理员阻止的写入工具将逐步以“Always ask”开启。已阻止的工具或连接器保持阻止；若设为“Always allow”，Claude 可能不再询问，包括在“Automatically approve”模式及部分定时任务中。管理员可在 Connectors 审查并阻止工具，保存后未阻止工具立即开启，成员此前的 Always allow 选择也可能生效。

### 用途

组织可据此在变更前盘点写入权限，明确需要阻止的工具，并复核成员既有自动允许设置，避免未预期的写入操作。

### 证据与限制

变更仅针对指定计划、添加日期和未被阻止工具的组织范围；Always allow 可能跳过人工确认，定时任务等场景需单独检查权限风险。

[原文](https://claude.com/changelog/microsoft-365-write-tools-turning-on)
